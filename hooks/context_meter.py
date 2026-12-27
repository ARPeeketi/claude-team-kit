#!/usr/bin/env python3
"""PostToolUse context meter for agents — tells an agent how many tokens are in ITS OWN context.

Why: the kit sizes its work in tokens (plan a gate for 500–600k, raise a hand at 900k, continue an agent into
the next gate only below 300k). An agent cannot see its own context size, so this hook measures it and says so.

What it does, on every tool call made INSIDE an agent (never in the main session):
  - reads the last `usage` block of the agent's own transcript and adds up the tokens in context
    (input + cache-creation + cache-read), the way the status line counts them;
  - writes the reading to `<session scratchpad>/context_<agent id>.json`, where the agent and its supervisor can
    read it at any time;
  - speaks to the agent only when it crosses a 100k step (a gate agent also at its first reading), so a short
    helper never hears from it. At 900k a gate agent is told it has reached its hand-raise point.

HONEST LIMITS. It relies on three things Claude Code does today and does not promise: a tool call inside an
agent carries `agent_id` and `agent_type`; the agent's transcript is at
`<dir of transcript_path>/<session id>/subagents/agent-<agent id>.jsonl`; the payload names a `scratchpad_dir`.
If any of these is missing the hook does nothing and exits quietly — the agent then reports "no measured
reading", which the skills already handle. The 1M window for gate agents is the size the kit PLANS with; this
hook does not measure the window. It never blocks anything.
"""
import json
import os
import re
import sys
import tempfile
import time

STEP = 100_000
HAND_RAISE = 900_000
SEAT_WINDOW = 1_000_000
SEAT_NAMES = ("gate-lead", "engineer")       # also matched as "<plugin>:gate-lead"


def last_usage(path):
    """(model, tokens in context) from the LAST usage block of a transcript; reads the tail first."""
    size = os.path.getsize(path)
    for back in (400_000, 4_000_000, size):
        with open(path, "rb") as f:
            f.seek(max(0, size - back))
            lines = f.read().decode("utf-8", "replace").splitlines()
        for ln in reversed(lines):
            try:
                msg = json.loads(ln).get("message")
            except Exception:
                continue
            u = msg.get("usage") if isinstance(msg, dict) else None
            if isinstance(u, dict):
                return msg.get("model"), sum(int(u.get(k) or 0) for k in
                                             ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        if back >= size:
            break
    return None, None


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    agent = str(payload.get("agent_id") or "")
    session = str(payload.get("session_id") or "")
    tp = payload.get("transcript_path") or ""
    if not agent or not session or not tp or not re.fullmatch(r"[A-Za-z0-9_-]+", agent):
        return                                   # the main session, or a payload this hook does not understand
    own = os.path.join(os.path.dirname(os.path.expanduser(tp)), session, "subagents", f"agent-{agent}.jsonl")
    try:
        model, used = last_usage(own)
    except Exception:
        return
    if used is None:
        return                                   # no reply recorded yet
    atype = str(payload.get("agent_type") or "")
    seat = atype.split(":")[-1] in SEAT_NAMES
    window = SEAT_WINDOW if seat else None

    meter = ""
    sp = payload.get("scratchpad_dir") or ""
    if sp and os.path.isdir(sp):
        meter = os.path.join(sp, f"context_{agent}.json")
        try:
            with open(meter, "w") as f:
                json.dump({"agent_id": agent, "agent_type": atype, "model": model, "tokens_in_context": used,
                           "window_tokens": window,
                           "window_source": "the kit's planning size for a gate agent (stated, not measured)" if seat else None,
                           "timestamp": int(time.time())}, f)
        except Exception:
            meter = ""

    state_path = os.path.join(tempfile.gettempdir(), f"team-kit-ctx-{session}-agent-{agent}.json")
    try:
        with open(state_path) as f:
            last = int(json.load(f).get("lastStep"))
    except Exception:
        last = None
    step = used // STEP
    speak = (last is None and (seat or step > 0)) or (last is not None and step > last)
    if last is None or step != last:
        try:
            with open(state_path, "w") as f:
                json.dump({"lastStep": step}, f)
        except Exception:
            pass
    if not speak:
        return
    msg = f"CONTEXT METER — your OWN context, measured from your transcript: {used // 1000}k tokens in context"
    if window:
        msg += f" of the {window // 1000}k window the kit plans with"
    msg += "."
    if meter:
        msg += f" Current reading at any time: {meter}."
    if seat:
        msg += (" You are at or past 900k: this is the hand-raise point of your definition."
                if used >= HAND_RAISE else " Hand-raise point: 900k.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)

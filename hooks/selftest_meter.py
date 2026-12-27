#!/usr/bin/env python3
"""Self-test of context_meter.py — made-up transcripts in a temp folder, nothing real is read.

    python3 hooks/selftest_meter.py
"""
import json
import os
import subprocess
import sys
import tempfile

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "context_meter.py")


def run(payload):
    p = subprocess.run([sys.executable, HOOK], input=json.dumps(payload), capture_output=True, text=True)
    return p.returncode, p.stdout.strip()


def main():
    root = tempfile.mkdtemp(prefix="meter_selftest_")
    sid = os.path.basename(root)      # a fresh id per run: the hook remembers, per session, the last step it spoke at
    sub = os.path.join(root, sid, "subagents")
    sp = os.path.join(root, "scratch")
    os.makedirs(sub)
    os.makedirs(sp)
    main_tp = os.path.join(root, sid + ".jsonl")
    open(main_tp, "w").close()

    def transcript(agent, tokens):
        with open(os.path.join(sub, f"agent-{agent}.jsonl"), "w") as f:
            f.write(json.dumps({"message": {"model": "m", "usage": {"input_tokens": 10, "cache_read_input_tokens": tokens - 10}}}) + "\n")

    def payload(agent, atype):
        return {"session_id": sid, "transcript_path": main_tp, "scratchpad_dir": sp, "agent_id": agent, "agent_type": atype}

    checks = []
    rc, out = run({"session_id": sid, "transcript_path": main_tp, "scratchpad_dir": sp})
    checks.append(("the main session: silent, exit 0", rc == 0 and out == ""))

    transcript("aaa1", 40_000)
    rc, out = run(payload("aaa1", "team-kit:gate-lead"))
    checks.append(("a gate agent hears its first reading", rc == 0 and "40k tokens" in out and "Hand-raise point: 900k" in out))
    reading = json.load(open(os.path.join(sp, "context_aaa1.json")))
    checks.append(("the reading file is written", reading["tokens_in_context"] == 40_000 and reading["window_tokens"] == 1_000_000))
    rc, out = run(payload("aaa1", "team-kit:gate-lead"))
    checks.append(("no second message inside the same 100k step", rc == 0 and out == ""))
    transcript("aaa1", 215_000)
    rc, out = run(payload("aaa1", "team-kit:gate-lead"))
    checks.append(("a message when a 100k step is crossed", "215k tokens" in out))
    transcript("aaa1", 905_000)
    rc, out = run(payload("aaa1", "team-kit:gate-lead"))
    checks.append(("the hand-raise line at 900k", "at or past 900k" in out))

    transcript("bbb2", 30_000)
    rc, out = run(payload("bbb2", "team-kit:locator"))
    checks.append(("a short helper is not spoken to", rc == 0 and out == ""))
    checks.append(("but its reading file is written", os.path.isfile(os.path.join(sp, "context_bbb2.json"))))

    rc, out = run(payload("ccc3", "team-kit:engineer"))
    checks.append(("no transcript yet: silent, exit 0", rc == 0 and out == ""))
    p = subprocess.run([sys.executable, HOOK], input="not json", capture_output=True, text=True)
    checks.append(("a payload it cannot read: silent, exit 0", p.returncode == 0 and p.stdout.strip() == ""))

    bad = 0
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
        bad += not ok
    print(f"\nRESULT: {len(checks) - bad} passed, {bad} failed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""PreToolUse guard on Bash — git commands an agent must not run on its own.

It reads the command the Bash tool is about to run, finds every `git` and `gh` invocation in it
(command position per shell segment; heredoc bodies are data; operators are tokens, so a quoted
`&&` or `>` is not an operator) and then allows, asks, or denies:
  - `git push` / `git merge`: a GUARD-ISSUED ask, every time, in every form — the settings ask rule
    `Bash(git push:*)` is a prefix match and cannot see `git -C <repo> push`; a chained one is denied
    (the prompt must cover exactly one command); a force-push is denied.
  - the destructive classes are denied (undo with an edit, never with git): restore · checkout ·
    reset --hard/--mixed · clean · branch -D / -f · switch -f · `git show REV:file > file`;
    `stash drop|clear` asks.
  - gh: `repo delete` denied; `pr merge` / `api` / `release delete` / `repo archive|rename` ask.
  - a stale 0-byte index.lock is reported with the command for the user (never deleted here) ·
    a crash of this guard becomes an ask, never a silent allow · pytest piped through head / tail /
    grep is denied (SIGPIPE kills its subprocesses).
Every row is pinned in this folder's selftest.sh, on throwaway repos only.
"""
import json, os, re, shlex, subprocess, sys, time


def _fail_closed(exc_type, exc, tb):
    """Crash net: a guard that crashes must
    not wave the command through — CC treats a traceback as a non-blocking error and RUNS the tool.
    Emit an ASK (the user can still approve a command the guard merely failed to parse)."""
    try:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                f"git_guard CRASHED ({exc_type.__name__}: {exc}) — the command was NOT verified. "
                "Approve only if you have read it yourself; otherwise deny and report the traceback.")}}))
        sys.stdout.flush()
    finally:
        os._exit(0)

sys.excepthook = _fail_closed

def tok(seg):
    """shlex-tokenize so quoted args stay single tokens (`git -c user.name="A B C" commit`
    defeats a whitespace split: the quoted value breaks the option parser)."""
    try:
        return shlex.split(seg, posix=True)
    except ValueError:
        return seg.strip().split()

def tok_ops(text):
    """shlex WITH punctuation_chars: unquoted shell operators (|, ||, &&, ;, >, >>,
    &>, >&, parens) become their OWN tokens even with no surrounding whitespace,
    while quoted ones stay inside their word. plain tok()
    keeps `a|b` as ONE token — never use it for operator-position logic. Fallback on
    unbalanced quotes (heredoc bodies) = whitespace split, same degradation as tok()."""
    try:
        lex = shlex.shlex(text, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        return list(lex)
    except ValueError:
        return text.strip().split()

def strip_heredocs(text):
    """Drop heredoc BODY lines — stdin DATA, not commands (prose like
    `git reset --hard` or `pytest | head` inside a heredoc'd note must
    not fire the guard; parse-the-COMMAND applies at LINE level too). The heredoc
    command line itself is kept. `<<-EOF` tokenizes as '<<','-EOF' (dash stripped);
    `<<<` here-strings are a distinct token and never match. Lenient terminator
    (stripped line == marker): over-skipping fails safe for THIS guard's classes
    only via the ask/deny rules on the outer command; resuming early re-scans data."""
    out, pending = [], []
    for line in text.splitlines():
        if pending:
            if line.strip() == pending[0]:
                pending.pop(0)
            continue
        toks = tok_ops(line)
        for j, t in enumerate(toks):
            if t in ("<<", "<<-") and j + 1 < len(toks):
                m = toks[j + 1]
                if t == "<<" and m.startswith("-"):
                    m = m[1:]
                if m:
                    pending.append(m)
        out.append(line)
    return "\n".join(out)

def _is_chained(full_cmd):
    """True if the command chains/pipes/substitutes — a permission prompt on it would
    not cover exactly one invocation. TOKEN-based so a quoted '&&' inside a merge/
    commit message does not count (`git merge -m "T3 && T4"` is one command)."""
    if "`" in full_cmd or "$(" in full_cmd or "\n" in full_cmd.strip():
        return True
    return any(t in ("&&", "||", ";", "|", "|&", "&", "(", ")")
               for t in tok_ops(full_cmd))

def deny(msg):
    print(f"BLOCKED by git_guard: {msg}", file=sys.stderr)
    sys.exit(2)

def ask(msg):
    # guard-issued permission prompt — reaches forms the settings prefix
    # patterns cannot express (e.g. `git -C <repo> push`).
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": msg}}))
    sys.exit(0)

try:
    payload = json.load(sys.stdin)
except Exception:
    sys.exit(0)

cmd = (payload.get("tool_input") or {}).get("command", "") or ""
cwd = payload.get("cwd") or os.getcwd()
if os.environ.get("GIT_GUARD_CRASH_PROBE"):
    raise RuntimeError("crash probe (selftest) — the fail-closed net must turn this into an ask")
if not cmd.strip():
    sys.exit(0)

# --- pytest piped through truncation: SIGPIPE kills the subprocess ---
# Forms that must be caught: `pytest -x|head` (no whitespace around the pipe) and
# `cd X && pytest | head` / `echo start; pytest | head` (the command feeding the pipe
# is not the first one on the line). So: tok_ops() operator tokens -> per-line
# pipelines -> the command IMMEDIATELY left of each `|` is the one judged. This rule has NO backstop
# (SIGPIPE is not a filesystem op — neither sandbox nor settings can catch it).
def _is_pytest_cmd(tk):
    """True iff this command's head is pytest: `pytest`, `py.test`, .../bin/pytest,
    or `python -m pytest`. VAR=x prefixes and sudo/command/env/nohup/nice/time
    wrappers are skipped. A quoted 'pytest' ARGUMENT is not a match."""
    i = 0
    while i < len(tk):
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tk[i]):
            i += 1
            continue
        if tk[i] in ("sudo", "command", "env", "nohup", "nice", "time"):
            # env's VAR=x arguments are eaten by the VAR= branch on the next pass
            # (`time pytest | head`, `env PYTHONPATH=. pytest | head`)
            i += 1
            while i < len(tk) and tk[i].startswith("-"):
                i += 1
            continue
        break
    if i >= len(tk):
        return False
    head_ = os.path.basename(tk[i])
    if head_ in ("pytest", "py.test"):
        return True
    if head_.startswith("python"):                   # python -m pytest
        rest = tk[i + 1:]
        return "-m" in rest and rest.index("-m") + 1 < len(rest) \
            and rest[rest.index("-m") + 1] == "pytest"
    return False

_PIPE_SEPS = ("&&", "||", ";", "&", "(", ")")

def _pipelines(tokens):
    """Token stream -> pipelines; each pipeline = commands (token lists) joined by
    unquoted `|`/`|&`. Separator tokens end the current pipeline, so the command
    left of a `|` is always the one actually feeding the pipe."""
    pipes, cmds, cur = [], [], []
    for t in tokens:
        if t in ("|", "|&"):
            cmds.append(cur)
            cur = []
        elif t in _PIPE_SEPS:
            cmds.append(cur)
            pipes.append(cmds)
            cmds, cur = [], []
        else:
            cur.append(t)
    cmds.append(cur)
    pipes.append(cmds)
    return pipes

for _line in strip_heredocs(cmd).splitlines():
    for _cmds in _pipelines(tok_ops(_line)):
        for _k in range(len(_cmds) - 1):
            _l, _r = _cmds[_k], _cmds[_k + 1]
            if _l and _r and _is_pytest_cmd(_l) \
                    and os.path.basename(_r[0]) in ("head", "tail", "grep"):
                deny("piping pytest through head/tail/grep — SIGPIPE kills pytest "
                     "subprocesses. Redirect to a file (`> log 2>&1`) and read the "
                     "file instead.")

# --- split into shell segments; walk each for a command-position `git` ---
# heredoc bodies stripped first: a note containing a bare `git push` line as PROSE
# is data, not an invocation
segments = [s for s in re.split(r"&&|\|\||;|\||\n", strip_heredocs(cmd)) if s.strip()]
base_dir = cwd          # tracks `cd X && ...`
git_invocations = []    # (subcommand, args_after_sub, segment_text, dir_at_invocation)

for seg in segments:
    tk = tok(seg)
    if not tk:
        continue
    i = 0
    while i < len(tk) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tk[i]):  # env prefixes
        i += 1
    if i >= len(tk):
        continue
    head = tk[i]
    if head == "cd" and i + 1 < len(tk):
        target = tk[i + 1]
        base_dir = target if os.path.isabs(target) else os.path.normpath(os.path.join(base_dir, target))
        continue
    if head in ("sudo", "command") and i + 1 < len(tk):
        i += 1
        head = tk[i]
    if head != "git":
        continue
    args = tk[i + 1:]
    j, c_path = 0, None
    while j < len(args):  # global git options before the subcommand
        a = args[j]
        if a == "-C" and j + 1 < len(args):
            c_path = args[j + 1]; j += 2; continue
        if a == "-c" and j + 1 < len(args):
            j += 2; continue
        if a.startswith("-"):
            j += 1; continue
        break
    if j >= len(args):
        continue
    inv_dir = c_path if c_path else base_dir
    if not os.path.isabs(inv_dir):
        inv_dir = os.path.normpath(os.path.join(base_dir, inv_dir))
    git_invocations.append((args[j], args[j + 1:], seg, inv_dir))

# --- gh CLI: remote-GitHub-state changes get the same explicit-approval gate
#     as push/merge ---
for seg in segments:
    tk = seg.strip().split()
    i = 0
    while i < len(tk) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tk[i]):
        i += 1
    if i >= len(tk) or tk[i] != "gh":
        continue
    words = tuple(a for a in tk[i + 1:] if not a.startswith("-"))
    if words[:2] == ("repo", "delete"):
        deny("`gh repo delete` is banned outright — remote repo deletion is user-only.")
    if words[:1] == ("api",) or words[:2] in (("pr", "merge"), ("release", "delete"),
                                              ("repo", "archive"), ("repo", "rename")):
        if _is_chained(cmd):
            deny("gh remote-state commands (pr merge / api / release delete / repo archive|"
                 "rename) must be single standalone commands so the permission prompt covers "
                 "exactly this invocation.")
        ask(f"`gh {' '.join(words[:2])}` changes remote GitHub state — the user's explicit "
            "approval is required every time.")

if not git_invocations:
    sys.exit(0)

# --- a STALE 0-byte index.lock blocks a commit or a `git switch` with no git running that the session can
# see. The guard NEVER deletes it (a live git in a parallel session is possible) and never blocks: for a git
# command that needs the index it adds one line naming the lock, its age and the exact rm command for the USER.
LOCK_SUBS = {"add", "commit", "switch", "merge", "stash", "rebase", "pull", "cherry-pick", "revert", "mv", "rm", "reset"}
LOCK_STALE_S = 600
lock_note = None
for _sub, _rest, _seg, _dir in git_invocations:
    if _sub not in LOCK_SUBS:
        continue
    try:
        _gd = subprocess.run(["git", "-C", _dir, "rev-parse", "--absolute-git-dir"],
                             capture_output=True, text=True, timeout=5).stdout.strip()
        _lk = os.path.join(_gd, "index.lock") if _gd else ""
        _st = os.stat(_lk) if _lk else None
    except Exception:
        _st = None
    if _st is not None and _st.st_size == 0 and time.time() - _st.st_mtime > LOCK_STALE_S:
        lock_note = (f"[git_guard] STALE LOCK: {_lk} is 0 bytes and {int((time.time() - _st.st_mtime) // 60)} min old — "
                     "this git command will fail on it. Do NOT delete it yourself (a git in a parallel session is "
                     f"possible). Tell the user and give them this exact command: ! rm {_lk}")
        break

for sub, rest, seg, inv_dir in git_invocations:
    if sub == "restore":
        deny("`git restore` is banned — undo with an inverse edit, never with git (Edit-to-undo policy).")
    if sub == "checkout":
        deny("`git checkout` is banned (Edit-to-undo policy). Branch switching uses "
             "`git switch`; file restores use inverse Edits.")
    if sub == "switch" and any(a in ("--discard-changes", "-f", "--force") for a in rest):
        deny("`git switch --discard-changes/-f/--force` throws away uncommitted work — the exact "
             "loss the banned `git checkout -f` causes, and this guard recommends `switch` as the "
             "safe alternative, so the hole was self-inflicted. Plain `git switch` is fine; "
             "restore files with inverse Edits (Edit-to-undo policy).")
    if sub == "clean":
        deny("`git clean` is banned — it would delete untracked work that git does not protect.")
    if sub == "reset" and any(a in ("--hard", "--mixed") for a in rest):
        deny("`git reset --hard/--mixed` is banned — Edit-to-undo policy.")
    if sub == "branch" and "-D" in rest:
        deny("`git branch -D` (force-delete) is user-only.")
    if sub == "branch" and any(a in ("-f", "--force") for a in rest):
        deny("`git branch -f/--force` force-moves a branch ref to another commit — "
             "history rewrite by another name; user-only (Edit-to-undo / "
             "main-protection).")
    if sub == "stash" and rest[:1] and rest[0] in ("drop", "clear"):
        # ASK, not deny: `stash drop` is the standard cleanup after a pop-with-conflicts —
        # a deny would strand a legitimate flow. Ask = the push/merge pattern: autonomy
        # preserved, explicit approval exactly at the loss point.
        ask(f"`git stash {rest[0]}` discards stashed work (Edit-to-undo class) — "
            "explicit approval required at the loss point.")
    if sub == "push" and any(a == "-f" or a.startswith("--force") for a in rest):
        deny("force-push is banned outright.")
    if sub == "show" and any(t in ("&>", "&>>") or re.match(r"^\d?>{1,2}", t)
                             for t in tok_ops(seg)):
        # operator TOKENS, not `">" in seg` — a quoted `>` (--format="a > b") is not
        # a redirect
        deny("`git show REV:file > file` is checkout wearing a different hat (a banned restore).")
    if sub in ("push", "merge"):
        # explicit user approval EVERY time: must be THE ONLY command, unchained,
        # so the prompt covers exactly this invocation.
        if _is_chained(cmd):
            deny("`git push`/`git merge` must be a single standalone command (no chains/pipes/"
                 "substitutions) so the permission prompt can request the user's explicit "
                 "approval — required every time.")
        ask(f"`git {sub}` requires the user's explicit approval every time. Guard-issued ask: "
            "covers all invocation forms incl. `git -C <repo>`, which a settings ask pattern cannot match.")

if lock_note:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": lock_note}}))
sys.exit(0)

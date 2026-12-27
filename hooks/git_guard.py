#!/usr/bin/env python3
"""PreToolUse guard on Bash — git commands an agent must not run on its own.

It reads the command the Bash tool is about to run, finds every `git` and `gh` invocation in it
(command position per shell segment; heredoc bodies are data; operators are tokens, so a quoted
`&&` or `>` is not an operator) and then allows, asks, or denies:
  - `git push` / `git merge`: a GUARD-ISSUED ask, every time, in every form — the settings ask rule
    `Bash(git push:*)` is a prefix match and cannot see `git -C <repo> push`; a chained one is denied
    (the prompt must cover exactly one command); a force-push is denied.
    (`-f`, `--force…`, `--mirror`, a `+<ref>` refspec).
  - the commands that throw uncommitted work away are denied: restore · the checkout forms that
    overwrite files (`checkout -- <path>`, `checkout .`, `-f`; switching or creating a branch is
    allowed) · reset --hard/--merge/--keep · clean · branch -D / -f · switch -f ·
    `git show REV:file > file`; `stash drop|clear` asks.
  - gh: `repo delete` denied; `pr merge` / `release delete` / `repo archive|rename` and an `api`
    call that WRITES (a method other than GET, or fields / a body) ask; a read-only `api` call passes.
  - a stale 0-byte index.lock is reported with the command for the user (never deleted here) ·
    a crash of this guard becomes an ask, never a silent allow.
  - NOT git, and here because it loses work the same silent way: pytest piped through head / tail /
    grep is denied (the pipe closing early kills pytest's subprocesses).
Reach: direct commands; commands joined by `&&`, `||`, `;`, `|`, a single `&` or a newline; commands
inside parentheses, braces, `$( )` or backticks; after `if` / `then` / `do` / `else`; behind the usual
wrappers (sudo · command · exec · env · nohup · nice · time · timeout · stdbuf · setsid · xargs); and a
`bash|sh|zsh -c "<command>"` string. It does not follow scripts, aliases or `eval`: it is a guard
against the common mistake, not a jail. The sandbox is the jail.
The rows are pinned in this folder's selftest.sh, on throwaway repos only. This file is maintained
by hand in the kit (it began as a copy of the author's own guard).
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
def _inner_commands(text):
    """The command strings handed to a shell with `-c` (`bash -c "git reset --hard"`), so the guard
    reads them too; nested one level deep."""
    found, tk = [], tok(text)
    for k, t in enumerate(tk):
        if os.path.basename(t) in ("bash", "sh", "zsh", "dash"):
            for j in range(k + 1, min(k + 4, len(tk))):
                if tk[j].startswith("-") and "c" in tk[j].lstrip("-") and j + 1 < len(tk):
                    found.append(tk[j + 1])
                    break
    return found


def _substitutions(text):
    """The text inside every `$( … )` and every pair of backticks that the shell would RUN — anywhere except
    inside single quotes (there it is data). A substitution inside double quotes is one word to the
    tokenizer, so it is pulled out here and scanned as its own command line."""
    out, i, n, sq, dq = [], 0, len(text), False, False
    while i < n:
        c = text[i]
        if c == "\\" and not sq:
            i += 2
            continue
        if c == "'" and not dq:
            sq = not sq
        elif c == '"' and not sq:
            dq = not dq
        elif not sq and c == "$" and text[i + 1:i + 2] == "(":
            depth, j = 1, i + 2
            while j < n and depth:
                depth += (text[j] == "(") - (text[j] == ")")
                j += 1
            out.append(text[i + 2:j - 1] if depth == 0 else text[i + 2:])
            i += 1              # carry on INSIDE it: a nested substitution is found on a later pass
        elif not sq and c == "`":
            j = text.find("`", i + 1)
            if j < 0:
                break
            out.append(text[i + 1:j])
            i = j
        i += 1
    return out


_PUNCT = "();<>|&\n"
_VAR = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
# words that may stand in front of a command without being it
_KEYWORDS = ("then", "do", "else", "elif", "if", "while", "until", "!", "{", "}", "{}")
_WRAPPERS = ("sudo", "command", "builtin", "exec", "env", "nohup", "nice", "time", "xargs", "timeout",
             "stdbuf", "setsid")


def _segments(text):
    """The command line as a list of SEGMENTS, each a list of tokens. A segment ends at an unquoted `&&`,
    `||`, `;`, `|`, a single `&`, a parenthesis or a newline — so `(cd repo && git push)`, `a & git push`
    and `echo $(git clean -fd)` each give a segment that STARTS with git. Quoted operators stay inside
    their word. On unbalanced quotes: a plain split around the same characters."""
    try:
        lex = shlex.shlex(text, posix=True, punctuation_chars=_PUNCT)
        lex.whitespace = " \t\r"
        lex.whitespace_split = True
        lex.commenters = ""
        toks = list(lex)
    except ValueError:
        toks = [t for t in re.split(r"[ \t\r]+", re.sub(r"([();|&\n])", r" \1 ", text)) if t]
    segs, cur = [], []
    for t in toks:
        if all(c in _PUNCT for c in t) and (set(t) & set("();|\n") or t in ("&", "&&")):
            if cur:
                segs.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        segs.append(cur)
    return segs


def _head_index(tk):
    """Index of the word that is the command: past VAR=x prefixes, shell keywords (`then`, `do`, `{` …) and
    wrappers (`sudo`, `exec`, `timeout 5`, `nice -n 5`, `xargs -n 1` …) with their flags and numbers."""
    i = 0
    while i < len(tk):
        t = tk[i]
        if _VAR.match(t) or t in _KEYWORDS:
            i += 1
            continue
        if os.path.basename(t) in _WRAPPERS:
            i += 1
            while i < len(tk) and (tk[i].startswith("-") or _VAR.match(tk[i])
                                   or re.match(r"^\d+(\.\d+)?[smhd]?$", tk[i])):
                i += 1
            continue
        break
    return i


scan_text = strip_heredocs(cmd)
for _inner in _inner_commands(scan_text):
    scan_text += "\n" + strip_heredocs(_inner)
for _inner in _substitutions(scan_text):
    scan_text += "\n" + _inner
segments = _segments(scan_text)
base_dir = cwd          # tracks `cd X && ...`
git_invocations = []    # (subcommand, args_after_sub, segment_tokens, dir_at_invocation)

for tk in segments:
    i = _head_index(tk)
    if i >= len(tk):
        continue
    head = tk[i]
    if head == "cd" and i + 1 < len(tk):
        target = tk[i + 1]
        base_dir = target if os.path.isabs(target) else os.path.normpath(os.path.join(base_dir, target))
        continue
    if os.path.basename(head) != "git":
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
    git_invocations.append((args[j], args[j + 1:], tk, inv_dir))

# --- gh CLI: remote-GitHub-state changes get the same explicit-approval gate
#     as push/merge ---
for tk in segments:
    i = _head_index(tk)
    if i >= len(tk) or os.path.basename(tk[i]) != "gh":
        continue
    words = tuple(a for a in tk[i + 1:] if not a.startswith("-"))
    if words[:2] == ("repo", "delete"):
        deny("`gh repo delete` is banned outright — remote repo deletion is user-only.")
    # `gh api` only READS unless it names a method other than GET or sends fields / a body
    _flags = tk[i + 1:]
    _api_writes = words[:1] == ("api",) and (
        any(f in ("-f", "-F", "--field", "--raw-field", "--input") or f.startswith(("--field=", "--raw-field=", "--input="))
            for f in _flags)
        or any((f in ("-X", "--method") and k + 1 < len(_flags) and _flags[k + 1].upper() != "GET")
               or (f.startswith("--method=") and f.split("=", 1)[1].upper() != "GET")
               or (f.startswith("-X") and len(f) > 2 and f[2:].upper() != "GET")
               for k, f in enumerate(_flags)))
    if _api_writes or words[:2] in (("pr", "merge"), ("release", "delete"),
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
        deny("`git restore` overwrites files with an older version and the uncommitted work is gone for good. "
             "Undo a change by editing the file back instead.")
    if sub == "checkout":
        # switching or creating a branch is fine; the forms that OVERWRITE files in the working tree are not
        _plain = [a for a in rest if not a.startswith("-")]
        _overwrites = ("--" in rest or "." in rest or any(a in ("-f", "--force", "-p", "--patch") for a in rest)
                       or len(_plain) > 1
                       or any(os.path.exists(os.path.join(inv_dir, a)) for a in _plain))
        if _overwrites:
            deny("this form of `git checkout` overwrites files in the working tree, and the uncommitted work is "
                 "gone for good. Undo a change by editing the file back instead. (Switching or creating a "
                 "branch with `git checkout <branch>` / `-b`, or `git switch`, is allowed.)")
    if sub == "switch" and any(a in ("--discard-changes", "-f", "--force") for a in rest):
        deny("`git switch --discard-changes/-f/--force` throws away uncommitted work. Plain `git switch` is "
             "fine; undo a change by editing the file back.")
    if sub == "clean":
        deny("`git clean` deletes untracked files, which git cannot bring back.")
    if sub == "reset" and any(a in ("--hard", "--merge", "--keep") for a in rest):
        deny("`git reset --hard/--merge/--keep` rewrites the working tree and uncommitted work is gone for "
             "good. (`git reset` without these only un-stages, and is allowed.)")
    if sub == "branch" and "-D" in rest:
        deny("`git branch -D` deletes a branch even when its commits are not merged anywhere. That is the "
             "user's call.")
    if sub == "branch" and any(a in ("-f", "--force") for a in rest):
        deny("`git branch -f/--force` moves a branch to another commit, which can orphan the commits it "
             "pointed at. That is the user's call.")
    if sub == "stash" and rest[:1] and rest[0] in ("drop", "clear"):
        # ASK, not deny: `stash drop` is the standard cleanup after a pop-with-conflicts —
        # a deny would strand a legitimate flow. Ask = the push/merge pattern: autonomy
        # preserved, explicit approval exactly at the loss point.
        ask(f"`git stash {rest[0]}` discards stashed work for good — explicit approval required.")
    if sub == "push" and any(a in ("-f", "--mirror") or a.startswith("--force") or
                             (a.startswith("+") and len(a) > 1) for a in rest):
        deny("force-push is banned outright (`-f`, `--force…`, `--mirror`, or a `+<ref>` refspec): it "
             "overwrites history on the remote.")
    if sub == "show" and any(t in ("&>", "&>>") or re.match(r"^\d?>{1,2}", t)
                             for t in seg):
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

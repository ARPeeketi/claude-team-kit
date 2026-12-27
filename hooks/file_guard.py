#!/usr/bin/env python3
"""PreToolUse guard on Bash — deleting files.

The sandbox keeps a command inside the project folder. Inside it, nothing stops `rm -rf`. This guard does:

  1. A RECURSIVE delete (`rm -r`, `find … -delete`, `find … -exec rm`) is allowed only when every target is
     a path the guard can read and it lies INSIDE a throwaway place:
       - `tmp/` and `worktrees/` directly inside the project folder (inside them, never the folders themselves),
       - the system temp folders,
       - a cache folder anywhere: `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `node_modules`,
       - any folder you add: the environment variable TEAM_KIT_RM_OK, paths relative to the project folder,
         separated by `:` (set it under "env" in the project's settings file).
     Everything else is denied. So is a recursive delete whose target the guard cannot read (`$VAR`, `$( )`,
     names arriving through `xargs`).
  2. Nothing under `records/` (directly inside the project folder) is deleted, emptied or moved out:
     `rm`, `rmdir`, `unlink`, `shred`, `truncate`, `find -delete`, and `mv` to a place outside `records/`.
  3. Deleting single files by name elsewhere is allowed: an agent has to be able to remove what it made.

The project folder is CLAUDE_PROJECT_DIR, or the folder the command runs in when that is not set.

Reach: the same as the git guard — commands joined by `&&`, `||`, `;`, `|`, `&` or a newline, inside
parentheses, braces, `$( )` or backticks, after `then` / `do`, behind the usual wrappers, and a
`bash -c "<command>"` string. It does NOT see a delete done by a script, by a program (`python -c`,
`git clean` is the git guard's), or by a `>` that empties a file. It is a guard against the common mistake;
the sandbox is the wall around the project. A crash of this guard becomes a question to the user, never a
silent pass. The rows are pinned in selftest_file_guard.py, on throwaway folders only.
"""
import json, os, re, shlex, sys, tempfile


def _fail_closed(exc_type, exc, tb):
    try:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                f"file_guard CRASHED ({exc_type.__name__}: {exc}) — the command was NOT checked. "
                "Approve only if you have read it yourself.")}}))
        sys.stdout.flush()
    finally:
        os._exit(0)

sys.excepthook = _fail_closed


def deny(msg):
    print(f"BLOCKED by file_guard: {msg}", file=sys.stderr)
    sys.exit(2)


# ---------------------------------------------------------------- reading the command line
# (the same reader as git_guard.py; kept as a copy so each hook is one file)
def tok(seg):
    try:
        return shlex.split(seg, posix=True)
    except ValueError:
        return seg.strip().split()


def strip_heredocs(text):
    """Drop heredoc BODY lines: they are data, not commands."""
    out, pending = [], []
    for line in text.splitlines():
        if pending:
            if line.strip() == pending[0]:
                pending.pop(0)
            continue
        for m in re.finditer(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1", line):
            if not line[:m.start()].endswith("<"):          # `<<<` is a here-string
                pending.append(m.group(2))
        out.append(line)
    return "\n".join(out)


def _inner_commands(text):
    found, tk = [], tok(text)
    for k, t in enumerate(tk):
        if os.path.basename(t) in ("bash", "sh", "zsh", "dash"):
            for j in range(k + 1, min(k + 4, len(tk))):
                if tk[j].startswith("-") and "c" in tk[j].lstrip("-") and j + 1 < len(tk):
                    found.append(tk[j + 1])
                    break
    return found


def _substitutions(text):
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
            i += 1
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
_KEYWORDS = ("then", "do", "else", "elif", "if", "while", "until", "!", "{", "}")
_WRAPPERS = ("sudo", "command", "builtin", "exec", "env", "nohup", "nice", "time", "timeout", "stdbuf", "setsid")


def _segments(text):
    # find's own `\(`, `\)` and `\;` are arguments, not shell operators: keep them as words
    text = text.replace("\\(", " __LP__ ").replace("\\)", " __RP__ ").replace("\\;", " __SC__ ")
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
    """Index of the command word; also says whether the command gets its targets from `xargs`."""
    i, via_xargs = 0, False
    while i < len(tk):
        t = tk[i]
        if _VAR.match(t) or t in _KEYWORDS:
            i += 1
            continue
        base = os.path.basename(t)
        if base in _WRAPPERS or base == "xargs":
            via_xargs = via_xargs or base == "xargs"
            i += 1
            while i < len(tk) and (tk[i].startswith("-") or _VAR.match(tk[i]) or tk[i] == "{}"
                                   or re.match(r"^\d+(\.\d+)?[smhd]?$", tk[i])):
                i += 1
            continue
        break
    return i, via_xargs


# ---------------------------------------------------------------- the payload
try:
    payload = json.load(sys.stdin)
except Exception:
    sys.exit(0)

cmd = (payload.get("tool_input") or {}).get("command", "") or ""
cwd = payload.get("cwd") or os.getcwd()
if os.environ.get("FILE_GUARD_CRASH_PROBE"):
    raise RuntimeError("crash probe (self-test)")
if not cmd.strip():
    sys.exit(0)


def _real(p):
    """Absolute path with symlinks in the EXISTING part resolved (a link out of tmp/ must not pass as tmp/)."""
    return os.path.realpath(p)


PROJECT = _real(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
RECORDS = os.path.join(PROJECT, "records")
CACHE_NAMES = ("__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules")
THROWAWAY = [os.path.join(PROJECT, "tmp"), os.path.join(PROJECT, "worktrees")]
for _extra in (os.environ.get("TEAM_KIT_RM_OK") or "").split(":"):
    _extra = _extra.strip()
    if _extra and not os.path.isabs(_extra) and ".." not in _extra.split("/"):
        THROWAWAY.append(os.path.join(PROJECT, _extra))
TEMP_ROOTS = sorted({_real(p) for p in ("/tmp", "/var/tmp", tempfile.gettempdir(), os.environ.get("TMPDIR") or "/tmp")})


def _inside(path, root):
    """True when `path` is strictly inside `root`."""
    return path != root and path.startswith(root.rstrip(os.sep) + os.sep)


def _unreadable(t):
    return "$" in t or "`" in t


def _resolve(t, base):
    """A target word -> the real absolute path of its fixed part. A trailing glob (`tmp/x/*`) is judged by the
    folder it is in: the returned path is that folder plus a made-up name, so "strictly inside" still holds."""
    t = os.path.expanduser(t)
    parts = t.split("/")
    for k, part in enumerate(parts):
        if any(ch in part for ch in "*?["):
            t = "/".join(parts[:k] + ["__any__"])
            break
    return _real(t if os.path.isabs(t) else os.path.join(base, t))


def _throwaway(path):
    if any(_inside(path, _real(r)) for r in THROWAWAY):
        return True
    if any(_inside(path, r) for r in TEMP_ROOTS) and not _inside(path, PROJECT) and path != PROJECT:
        return True
    rel = os.path.relpath(path, PROJECT) if _inside(path, PROJECT) else ""
    return any(part in CACHE_NAMES for part in rel.split(os.sep)) if rel else False


def _in_records(path):
    return os.path.isdir(RECORDS) and (path == _real(RECORDS) or _inside(path, _real(RECORDS)))


def _operands(args):
    """The words of a command that are not options, up to the first redirect."""
    out, only_names = [], False
    for k, a in enumerate(args):
        if all(c in "<>&" for c in a):                      # a redirect: the rest is not a target
            if out and out[-1].isdigit() and k and args[k - 1] == out[-1]:
                out.pop()                                   # the `2` of `2>`
            break
        if a == "--":
            only_names = True
            continue
        if a.startswith("-") and not only_names:
            continue
        out.append(a)
    return out


WHY_RECURSIVE = ("a recursive delete is allowed only inside the throwaway places: `tmp/` and `worktrees/` in "
                 "the project folder, the system temp folders, and cache folders. To delete this, name the "
                 "files one by one, or ask the user to run the command themselves (`! <command>`). A folder "
                 "that is safe to wipe can be added to TEAM_KIT_RM_OK in the project's settings file.")
WHY_RECORDS = ("nothing under `records/` is deleted, emptied or moved out: it is the only copy of the plans, "
               "the check results and the session notes. Correct a record by editing it. If a file there "
               "really has to go, ask the user to do it.")


def _judge(tk, base):
    i, via_xargs = _head_index(tk)
    if i >= len(tk):
        return
    head, args = os.path.basename(tk[i]), tk[i + 1:]

    if head in ("rm", "rmdir", "unlink", "shred", "truncate"):
        flags = [a for a in args if a.startswith("-") and a != "--"]
        recursive = head == "rm" and any(
            a in ("--recursive",) or (not a.startswith("--") and ("r" in a or "R" in a)) for a in flags)
        targets = _operands(args)
        if head == "truncate":                              # `truncate -s 0 file`: the size is not a target
            targets = [t for t in targets if not re.match(r"^[+\-<>/%]?\d+[A-Za-z]*$", t)]
        # `$TMPDIR/…` is the one variable the guard reads: it is the temp folder by definition
        targets = [re.sub(r"^\$(TMPDIR\b|\{TMPDIR\})", lambda m: TEMP_ROOTS[0] if not os.environ.get("TMPDIR")
                          else _real(os.environ["TMPDIR"]), t) for t in targets]
        for t in targets:
            if _unreadable(t):
                if recursive:
                    deny(f"`{head} -r` on `{t}`: the guard cannot read where that points. " + WHY_RECURSIVE)
                continue
            p = _resolve(t, base)
            if _in_records(p):
                deny(f"`{head}` on `{t}`: " + WHY_RECORDS)
            if recursive and not _throwaway(p):
                deny(f"`rm -r` on `{t}`: " + WHY_RECURSIVE)
        if recursive and (via_xargs or not targets):
            deny("`rm -r` with its targets coming from `xargs` or not named: the guard cannot read what would "
                 "be deleted. " + WHY_RECURSIVE)
        return

    if head == "find":
        starts = []
        for a in args:
            if a.startswith("-") or a in ("__LP__", "!"):
                break
            starts.append(a)
        deletes = "-delete" in args
        for k, a in enumerate(args):
            if a in ("-exec", "-execdir", "-ok", "-okdir") and k + 1 < len(args) \
                    and os.path.basename(args[k + 1]) in ("rm", "rmdir", "unlink", "shred", "truncate"):
                deletes = True
        if not deletes:
            return
        for t in starts or ["."]:
            if _unreadable(t):
                deny(f"`find {t} … -delete`: the guard cannot read where that points. " + WHY_RECURSIVE)
            p = _resolve(t, base)
            if _in_records(p) or (os.path.isdir(RECORDS) and (_real(RECORDS) == p or _inside(_real(RECORDS), p))
                                  and not _throwaway(p)):
                deny(f"`find {t}` with a delete reaches `records/`: " + WHY_RECORDS)
            if not (_throwaway(p) or any(p == _real(r) for r in THROWAWAY)):
                deny(f"`find {t}` with a delete: " + WHY_RECURSIVE)
        return

    if head == "mv":
        names = _operands(args)
        if len(names) < 2 or any(_unreadable(n) for n in names):
            return
        dest = _resolve(names[-1], base)
        for t in names[:-1]:
            if _in_records(_resolve(t, base)) and not _in_records(dest):
                deny(f"`mv` of `{t}` to a place outside `records/`: " + WHY_RECORDS)


scan_text = strip_heredocs(cmd)
for _inner in _inner_commands(scan_text):
    scan_text += "\n" + strip_heredocs(_inner)
for _inner in _substitutions(scan_text):
    scan_text += "\n" + _inner

base_dir = cwd
for _tk in _segments(scan_text):
    _i, _ = _head_index(_tk)
    if _i < len(_tk) and _tk[_i] == "cd" and _i + 1 < len(_tk):
        _t = os.path.expanduser(_tk[_i + 1])
        base_dir = _t if os.path.isabs(_t) else os.path.normpath(os.path.join(base_dir, _t))
        continue
    _judge(_tk, base_dir)

sys.exit(0)

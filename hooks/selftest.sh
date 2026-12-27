#!/bin/bash
# Self-test of git_guard.py — hand-made payloads, DUMMIES ONLY.
# Every executed operation lives in $TMPDIR (throwaway git repos made here); every payload path is a
# dummy. No real repo is named, read or changed. Run after any edit of the hook:
#     bash <plugin folder>/hooks/selftest.sh
set -u
HOOKS_DIR="$(cd "$(dirname "$0")" && pwd)"
: "${TMPDIR:?TMPDIR must be set}"
pass=0; fail=0
if [ -f "$HOOKS_DIR/git_guard.py" ]; then pass=$((pass+1)); echo "PASS (exists) hook file git_guard.py"; else fail=$((fail+1)); echo "FAIL hook file MISSING: git_guard.py"; fi

root=$(mktemp -d "$TMPDIR/git_guard_selftest_XXXXXX")
repo="$root/docsrepo"      # a dummy repo checked out on main
mkdir -p "$repo" && git -C "$repo" init -q -b main >/dev/null 2>&1 && git -C "$repo" -c user.name=selftest -c user.email=selftest@example.invalid commit -q --allow-empty -m init >/dev/null 2>&1

bash_json() { python3 -c "import json,sys; print(json.dumps({'tool_name':'Bash','tool_input':{'command':sys.argv[1]},'cwd':sys.argv[2]}))" "$1" "$2"; }
t() { # t <expected exit> <label> <json>
  echo "$3" | python3 "$HOOKS_DIR/git_guard.py" >/dev/null 2>&1; local got=$?
  if [ "$got" -eq "$1" ]; then pass=$((pass+1)); echo "PASS ($got) $2"; else fail=$((fail+1)); echo "FAIL (got $got, want $1) $2"; fi
}
ta() { # ta <label> <json> — exit 0 AND an ask
  local out; out=$(echo "$2" | python3 "$HOOKS_DIR/git_guard.py" 2>/dev/null); local got=$?
  if [ "$got" -eq 0 ] && echo "$out" | grep -q '"permissionDecision": "ask"'; then pass=$((pass+1)); echo "PASS (ask) $1"; else fail=$((fail+1)); echo "FAIL (got exit $got, out=$out) $1"; fi
}
tq() { # tq <label> <json> — exit 0 and NO output at all
  local out; out=$(echo "$2" | python3 "$HOOKS_DIR/git_guard.py" 2>/dev/null); local got=$?
  if [ "$got" -eq 0 ] && [ -z "$out" ]; then pass=$((pass+1)); echo "PASS (quiet) $1"; else fail=$((fail+1)); echo "FAIL (got exit $got, out=$out) $1"; fi
}

echo "== push and merge: asked every time, in every form =="
ta "git push (cwd = the repo) -> ask"                 "$(bash_json 'git push origin main' "$repo")"
ta "git -C <repo> push (the no-cd form) -> ask"       "$(bash_json "git -C $repo push origin main" "$root")"
ta "git merge -> ask"                                  "$(bash_json "git -C $repo merge --no-ff topic" "$root")"
t 2 "chained push -> deny"                             "$(bash_json "git -C $repo add -A && git -C $repo push origin main" "$root")"
t 2 "force push -> deny"                               "$(bash_json "git -C $repo push --force origin main" "$root")"

echo "== the repo commits on main =="
tq "commit on main -> quiet allow (no branch confinement here)" "$(bash_json "git -C $repo commit -m msg" "$root")"
tq "add -A on main -> quiet allow"                     "$(bash_json "git -C $repo add -A" "$root")"
tq "add <path> -> quiet allow"                         "$(bash_json "git -C $repo add REBUILD/PROGRESS.md" "$root")"
tq "git status / log / diff -> quiet"                  "$(bash_json "git -C $repo status" "$root")"

echo "== gh: remote state =="
t 2 "gh repo delete -> deny"                           "$(bash_json 'gh repo delete someone/dummy --yes' "$root")"
ta "gh pr merge -> ask"                                "$(bash_json 'gh pr merge 5 --squash' "$root")"
tq "gh repo view -> quiet"                             "$(bash_json 'gh repo view someone/dummy' "$root")"

echo "== the destructive classes (the global Edit-to-undo rule) =="
t 2 "git restore"                                      "$(bash_json 'git restore 00-EXECUTIVE.md' "$repo")"
t 2 "git checkout -- file"                             "$(bash_json 'git checkout -- 00-EXECUTIVE.md' "$repo")"
t 2 "git reset --hard"                                 "$(bash_json 'git reset --hard HEAD~1' "$repo")"
t 2 "git clean"                                        "$(bash_json 'git clean -fd' "$repo")"
t 2 "git branch -D"                                    "$(bash_json 'git branch -D topic' "$repo")"
t 2 "git show REV:file > file"                         "$(bash_json 'git show HEAD~1:README.md > README.md' "$repo")"
ta "git stash drop -> ask"                             "$(bash_json 'git stash drop' "$repo")"
tq "git switch -c topic -> quiet"                      "$(bash_json 'git switch -c topic' "$repo")"

echo "== data is not a command · the crash net · the stale lock line =="
tq "a git push line inside a heredoc body is DATA"     "$(bash_json "cat <<'DOC'
git push --force origin main
DOC" "$repo")"
tq "prose mentioning git push in echo -> quiet"        "$(bash_json "echo 'never git push without asking'" "$repo")"
out=$(bash_json 'git status' "$repo" | GIT_GUARD_CRASH_PROBE=1 python3 "$HOOKS_DIR/git_guard.py" 2>/dev/null); rc=$?
if [ "$rc" -eq 0 ] && echo "$out" | grep -q '"permissionDecision": "ask"'; then pass=$((pass+1)); echo "PASS (ask) a crash of the guard -> ask (fail-closed)"; else fail=$((fail+1)); echo "FAIL (rc=$rc out=$out) crash -> ask"; fi
: > "$repo/.git/index.lock"; touch -t 202601010000 "$repo/.git/index.lock"
out=$(bash_json "git -C $repo commit -m msg" "$root" | python3 "$HOOKS_DIR/git_guard.py" 2>/dev/null); rc=$?
if [ "$rc" -eq 0 ] && echo "$out" | grep -q "! rm " && [ -f "$repo/.git/index.lock" ]; then pass=$((pass+1)); echo "PASS (nudge) stale 0-byte index.lock -> the rm command for the user, the lock not deleted"; else fail=$((fail+1)); echo "FAIL (rc=$rc out=${out:0:160}) stale lock"; fi

echo; echo "RESULT: $pass passed, $fail failed"
[ "$fail" -eq 0 ]

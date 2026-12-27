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
repo="$root/repo"          # a dummy repo checked out on main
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
tq "commit on main -> quiet allow" "$(bash_json "git -C $repo commit -m msg" "$root")"
tq "add -A on main -> quiet allow"                     "$(bash_json "git -C $repo add -A" "$root")"
tq "add <path> -> quiet allow"                         "$(bash_json "git -C $repo add notes.md" "$root")"
tq "git status / log / diff -> quiet"                  "$(bash_json "git -C $repo status" "$root")"

echo "== gh: remote state =="
t 2 "gh repo delete -> deny"                           "$(bash_json 'gh repo delete someone/dummy --yes' "$root")"
ta "gh pr merge -> ask"                                "$(bash_json 'gh pr merge 5 --squash' "$root")"
tq "gh repo view -> quiet"                             "$(bash_json 'gh repo view someone/dummy' "$root")"

echo "== the commands that throw work away =="
t 2 "git restore"                                      "$(bash_json 'git restore README.md' "$repo")"
t 2 "git checkout -- file"                             "$(bash_json 'git checkout -- README.md' "$repo")"
t 2 "git reset --hard"                                 "$(bash_json 'git reset --hard HEAD~1' "$repo")"
t 2 "git clean"                                        "$(bash_json 'git clean -fd' "$repo")"
t 2 "git branch -D"                                    "$(bash_json 'git branch -D topic' "$repo")"
t 2 "git show REV:file > file"                         "$(bash_json 'git show HEAD~1:README.md > README.md' "$repo")"
ta "git stash drop -> ask"                             "$(bash_json 'git stash drop' "$repo")"
tq "git switch -c topic -> quiet"                      "$(bash_json 'git switch -c topic' "$repo")"
t 2 "force push by +ref -> deny"                       "$(bash_json 'git push origin +main' "$repo")"
t 2 "push --mirror -> deny"                            "$(bash_json 'git push --mirror origin' "$repo")"
t 2 "push --force-with-lease -> deny"                  "$(bash_json 'git push --force-with-lease origin main' "$repo")"
t 2 "bash -c \"git reset --hard\" -> deny"              "$(bash_json 'bash -c "git reset --hard"' "$repo")"
t 2 "env X=1 git clean -fd -> deny"                    "$(bash_json 'env X=1 git clean -fd' "$repo")"
t 2 "git reset --keep -> deny"                         "$(bash_json 'git reset --keep HEAD~1' "$repo")"
tq "plain git reset (un-stage only) -> quiet"          "$(bash_json 'git reset' "$repo")"
tq "git reset --soft -> quiet"                         "$(bash_json 'git reset --soft HEAD~1' "$repo")"
t 2 "git switch -f -> deny"                            "$(bash_json 'git switch -f main' "$repo")"
t 2 "git branch -f -> deny"                            "$(bash_json 'git branch -f topic HEAD' "$repo")"
ta "git stash clear -> ask"                            "$(bash_json 'git stash clear' "$repo")"

echo "== the same commands inside shell structure =="
t 2 "(cd repo && git reset --hard) -> deny"            "$(bash_json "(cd $repo && git reset --hard)" "$root")"
t 2 "(git reset --hard) -> deny"                       "$(bash_json '(git reset --hard)' "$repo")"
t 2 "{ git reset --hard; } -> deny"                    "$(bash_json '{ git reset --hard; }' "$repo")"
t 2 "if true; then git reset --hard; fi -> deny"       "$(bash_json 'if true; then git reset --hard; fi' "$repo")"
t 2 "for …; do git reset --hard; done -> deny"         "$(bash_json 'for d in a b; do git reset --hard; done' "$repo")"
t 2 "sleep 0 & git reset --hard -> deny"               "$(bash_json 'sleep 0 & git reset --hard' "$repo")"
t 2 "exec git reset --hard -> deny"                    "$(bash_json 'exec git reset --hard' "$repo")"
t 2 "timeout 5 git clean -fd -> deny"                  "$(bash_json 'timeout 5 git clean -fd' "$repo")"
t 2 "nice -n 5 git clean -fd -> deny"                  "$(bash_json 'nice -n 5 git clean -fd' "$repo")"
t 2 "echo \$(git reset --hard) -> deny"                "$(bash_json 'echo $(git reset --hard)' "$repo")"
t 2 "echo \"\$(git reset --hard)\" (in double quotes) -> deny" "$(bash_json 'echo "$(git reset --hard)"' "$repo")"
t 2 "echo \`git clean -fd\` -> deny"                   "$(bash_json 'echo `git clean -fd`' "$repo")"
t 2 "(cd repo && git push) -> deny (not standalone)"   "$(bash_json "(cd $repo && git push)" "$root")"
t 2 "(git push origin main) -> deny (not standalone)"  "$(bash_json '(git push origin main)' "$repo")"
t 2 "if true; then git push; fi -> deny"               "$(bash_json 'if true; then git push; fi' "$repo")"
t 2 "while true; do git push; done -> deny"            "$(bash_json 'while true; do git push; done' "$repo")"
t 2 "sleep 0 & git push -> deny"                       "$(bash_json 'sleep 0 & git push' "$repo")"
ta "timeout 60 git push -> ask"                        "$(bash_json 'timeout 60 git push origin main' "$repo")"
t 2 "(gh repo delete …) -> deny"                       "$(bash_json '(gh repo delete someone/dummy --yes)' "$root")"
tq "single-quoted \$(git reset --hard) is data -> quiet" "$(bash_json "echo 'run \$(git reset --hard) never'" "$repo")"
tq "a quoted && in a commit message -> quiet"          "$(bash_json 'git commit -m "T3 && T4 (done); next"' "$repo")"
tq "(cd repo && git status) -> quiet"                  "$(bash_json "(cd $repo && git status)" "$root")"
tq "git log --format with parens, quoted -> quiet"     "$(bash_json "git log --format='%h (%an)' -3" "$repo")"

echo "== checkout: branches allowed, overwriting files denied =="
: > "$repo/README.md"
tq "git checkout main (a branch) -> quiet"             "$(bash_json 'git checkout main' "$repo")"
tq "git checkout -b feature -> quiet"                  "$(bash_json 'git checkout -b feature' "$repo")"
t 2 "git checkout . -> deny"                           "$(bash_json 'git checkout .' "$repo")"
t 2 "git checkout README.md (a file) -> deny"          "$(bash_json 'git checkout README.md' "$repo")"
t 2 "git checkout HEAD~1 -- README.md -> deny"         "$(bash_json 'git checkout HEAD~1 -- README.md' "$repo")"
t 2 "git checkout -f main -> deny"                     "$(bash_json 'git checkout -f main' "$repo")"

echo "== gh api: reads pass, writes ask · pytest piped through truncation =="
tq "gh api (a read) -> quiet"                          "$(bash_json 'gh api repos/someone/dummy' "$root")"
ta "gh api -X DELETE -> ask"                           "$(bash_json 'gh api -X DELETE repos/someone/dummy/issues/1' "$root")"
ta "gh api -f field=… -> ask"                          "$(bash_json 'gh api repos/someone/dummy/issues -f title=x' "$root")"
ta "gh release delete -> ask"                          "$(bash_json 'gh release delete v1' "$root")"
t 2 "pytest | tail -> deny"                            "$(bash_json 'pytest -q | tail -5' "$repo")"
t 2 "python -m pytest | grep -> deny"                  "$(bash_json 'python -m pytest | grep FAIL' "$repo")"
tq "pytest alone -> quiet"                             "$(bash_json 'pytest -q' "$repo")"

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

#!/usr/bin/env python3
"""Self-test of file_guard.py — a made-up project in a temp folder. The hook only READS the command text:
nothing is deleted by this test.

    python3 hooks/selftest_file_guard.py
"""
import json
import os
import subprocess
import sys
import tempfile

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "file_guard.py")


def main():
    base = tempfile.mkdtemp(prefix="file_guard_selftest_")
    proj = os.path.join(base, "project")
    for d in ("records/plans", "tmp/run1", "worktrees/a", "repos/app/src/__pycache__", "repos/app/build", "scratch"):
        os.makedirs(os.path.join(proj, d))
    open(os.path.join(proj, "records/plans/PLAN.md"), "w").close()
    os.symlink(os.path.join(proj, "repos"), os.path.join(proj, "tmp", "link_out"))
    bare = os.path.join(base, "bare")          # a project with no records folder and no tmp
    os.makedirs(os.path.join(bare, "src"))

    def run(command, cwd=proj, project=proj, extra=None, probe=False):
        env = dict(os.environ, CLAUDE_PROJECT_DIR=project)
        env.pop("TEAM_KIT_RM_OK", None)
        env.pop("FILE_GUARD_CRASH_PROBE", None)
        if extra:
            env["TEAM_KIT_RM_OK"] = extra
        if probe:
            env["FILE_GUARD_CRASH_PROBE"] = "1"
        p = subprocess.run([sys.executable, HOOK], input=json.dumps(
            {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": cwd}),
            capture_output=True, text=True, env=env)
        return p.returncode, p.stdout.strip()

    DENY, ALLOW = 2, 0
    rows = [
        # --- recursive deletes
        (DENY,  "rm -rf of a source folder",                    "rm -rf repos/app/src"),
        (DENY,  "rm -rf . (the project)",                       "rm -rf ."),
        (DENY,  "rm -rf of an absolute path in the project",    f"rm -rf {proj}/repos"),
        (DENY,  "rm -r with a glob outside the throwaway places", "rm -r repos/*"),
        (DENY,  "rm -rf tmp (the folder itself)",               "rm -rf tmp"),
        (DENY,  "rm -rf through a link out of tmp/",            "rm -rf tmp/link_out/app"),
        (DENY,  "rm -rf tmp/../repos",                          "rm -rf tmp/../repos"),
        (DENY,  "rm -rf $DIR (cannot be read)",                 "rm -rf $DIR"),
        (DENY,  "rm -fr, flags in another order",               "rm -fr repos/app"),
        (DENY,  "rm --recursive",                               "rm --recursive --force repos/app"),
        (DENY,  "find | xargs rm -rf",                          "find . -name '*.log' | xargs rm -rf"),
        (ALLOW, "rm -rf inside tmp/",                           "rm -rf tmp/run1"),
        (ALLOW, "rm -rf tmp/*",                                 "rm -rf tmp/*"),
        (ALLOW, "rm -rf inside worktrees/",                     "rm -rf worktrees/a"),
        (ALLOW, "rm -rf of a __pycache__",                      "rm -rf repos/app/src/__pycache__"),
        (ALLOW, "rm -rf in the system temp folder",             f"rm -rf {tempfile.gettempdir()}/some_scratch_dir"),
        (ALLOW, "rm -rf \"$TMPDIR/x\" (the one variable it reads)", 'rm -rf "$TMPDIR/build_scratch"'),
        (DENY,  "rm -rf $TMPDIR/../.. (climbing out)",          "rm -rf $TMPDIR/../../../../../../etc"),
        (ALLOW, "rm -rf with a redirect after it",             "rm -rf tmp/run1 2>/dev/null"),
        # --- the same inside shell structure
        (DENY,  "(cd repos && rm -rf app)",                     "(cd repos && rm -rf app)"),
        (DENY,  "bash -c \"rm -rf repos\"",                     'bash -c "rm -rf repos"'),
        (DENY,  "if …; then rm -rf repos; fi",                  "if true; then rm -rf repos; fi"),
        (DENY,  "true & rm -rf repos",                          "true & rm -rf repos"),
        (DENY,  "echo $(rm -rf repos)",                         "echo $(rm -rf repos)"),
        (DENY,  "sudo rm -rf repos",                            "sudo rm -rf repos"),
        (DENY,  "timeout 5 rm -rf repos",                       "timeout 5 rm -rf repos"),
        (ALLOW, "cd tmp && rm -rf run1",                        "cd tmp && rm -rf run1"),
        # --- find
        (DENY,  "find . -delete",                               "find . -name '*.md' -delete"),
        (DENY,  "find repos -exec rm",                          "find repos -type f -exec rm {} \\;"),
        (DENY,  "find with \\( … \\) -delete",                  "find repos \\( -name a -o -name b \\) -delete"),
        (ALLOW, "find tmp -delete",                             "find tmp -name '*.log' -delete"),
        (ALLOW, "find without a delete",                        "find . -name '*.py'"),
        # --- records
        (DENY,  "rm of one record file",                        "rm records/plans/PLAN.md"),
        (DENY,  "rm -f of a record by absolute path",           f"rm -f {proj}/records/plans/PLAN.md"),
        (DENY,  "rmdir inside records",                         "rmdir records/plans"),
        (DENY,  "truncate of a record",                         "truncate -s 0 records/plans/PLAN.md"),
        (DENY,  "shred of a record",                            "shred -u records/plans/PLAN.md"),
        (DENY,  "find records -delete",                         "find records -name '*.md' -delete"),
        (DENY,  "mv of a record out of records",                "mv records/plans/PLAN.md tmp/"),
        (ALLOW, "mv inside records",                            "mv records/plans/PLAN.md records/plans/PLAN_v1.md"),
        (ALLOW, "mv into records",                              "mv tmp/run1 records/plans/"),
        # --- ordinary work stays possible
        (ALLOW, "rm of one file by name",                       "rm repos/app/old_module.py"),
        (ALLOW, "rm -f of several files by name",               "rm -f repos/app/a.py repos/app/b.py"),
        (ALLOW, "rm *.pyc (not recursive)",                     "rm repos/app/*.pyc"),
        (ALLOW, "rmdir of an empty folder",                     "rmdir scratch"),
        (ALLOW, "git rm (the git guard's business)",            "git rm repos/app/old.py"),
        (ALLOW, "prose that mentions rm -rf",                   "echo 'never run rm -rf repos'"),
        (ALLOW, "rm -rf inside a heredoc body is data",         "cat <<'DOC'\nrm -rf repos\nDOC"),
        (ALLOW, "grep -r is not rm -r",                         "grep -r pattern repos"),
    ]
    checks = []
    for want, label, command in rows:
        rc, _ = run(command)
        checks.append((label, rc == want, f"got {rc}, want {want}"))

    rc, _ = run("rm -rf repos/app/build", extra="repos/app/build:scratch")
    checks.append(("TEAM_KIT_RM_OK does not allow the listed folder itself", rc == 2, f"got {rc}"))
    rc, _ = run("rm -rf repos/app/build/out", extra="repos/app/build:scratch")
    checks.append(("TEAM_KIT_RM_OK allows a delete inside a listed folder", rc == 0, f"got {rc}"))
    rc, _ = run("rm -rf repos", extra="../..")
    checks.append(("TEAM_KIT_RM_OK cannot point outside the project", rc == 2, f"got {rc}"))
    rc, _ = run("rm -rf src", cwd=bare, project=bare)
    checks.append(("a project with no records/ and no tmp/: rm -rf src is still denied", rc == 2, f"got {rc}"))
    rc, _ = run("rm src/a.py", cwd=bare, project=bare)
    checks.append(("… and rm of one file is still allowed", rc == 0, f"got {rc}"))
    rc, out = run("ls", probe=True)
    checks.append(("a crash of the guard becomes a question (never a silent pass)",
                   rc == 0 and '"permissionDecision": "ask"' in out, f"got {rc} {out[:60]}"))
    p = subprocess.run([sys.executable, HOOK], input="not json", capture_output=True, text=True)
    checks.append(("a payload it cannot read: exit 0", p.returncode == 0, f"got {p.returncode}"))

    bad = 0
    for label, ok, note in checks:
        print(("PASS " if ok else f"FAIL ({note}) ") + label)
        bad += not ok
    still = os.path.isfile(os.path.join(proj, "records/plans/PLAN.md")) and os.path.isdir(os.path.join(proj, "repos/app/src"))
    print(("PASS " if still else "FAIL ") + "nothing in the made-up project was deleted by the test")
    bad += not still
    print(f"\nRESULT: {len(checks) + 1 - bad} passed, {bad} failed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

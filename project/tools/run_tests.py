"""run_tests.py — run a repo's TEST TRUTH pytest command in a given checkout and write EVERYTHING to a log.

The one allowed way for a seat (gate-lead · engineer · worker) to log a test run: COMMAND SHAPE forbids `>` and
`|` (records/templates/COMMAND_SHAPE.md item 4), and a log must carry where the run happened.

usage (one plain Bash call, the project's venv interpreter as the FIRST token, every path absolute):
  <project root>/.venv/bin/python <project root>/records/tools/run_tests.py \
      <checkout dir> <log path> [--P] [--pythonpath <dir>]... [--threads <n>] -- <pytest args...>
  <project root>/.venv/bin/python <project root>/records/tools/run_tests.py --wait <log path> [<max seconds, default 540>]
  <project root>/.venv/bin/python <project root>/records/tools/run_tests.py --selftest

  <checkout dir>   the pytest cwd = the checkout under test (a detached worktree at the committed sha for a
                   recorded run); the folder of the interpreter running this script is PREPENDED to PATH
  --P              run the interpreter with -P (mutation runs: the cwd is not put ahead of PYTHONPATH)
  --pythonpath D   PREPEND D to PYTHONPATH (repeatable; e.g. a worktree's src first for a mutant run)
  --threads N      compute threads PER PROCESS, spawned children included (absent = each library's default)
  pytest args      exactly the TEST TRUTH args of the repo's rules file (`-rsf` is added if absent; never `-q`
                   on a recorded run)
  --wait           a bounded waiter for a run started in the background: returns when the log's final
                   `exit code:` line exists, or after the bound (exit 3 = still running)

The log carries: argv · cwd · PYTHONPATH · for the checkout AND every git repo beside it (a worktree set or
repos/): HEAD + `git status --porcelain` at START and at END · the whole pytest output · the exit code. The
runner prints the last summary line + the exit code and exits with pytest's code. Guarded by
`if __name__ == "__main__":` (spawn children re-import the parent's main module).
"""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PY = sys.executable                      # run this script with the project's venv interpreter
VENV_BIN = os.path.dirname(PY)
WAIT_POLL_S = 5
#: what ``--threads`` sets; a spawned child inherits them
THREAD_VARS = ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS")


def _git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return (r.stdout + r.stderr).rstrip()


def _repos_beside(checkout):
    """The checkout itself + every git repo in its parent folder (a worktree set, or repos/)."""
    found = [checkout]
    for p in sorted(checkout.parent.iterdir()):
        if p != checkout and p.is_dir() and (p / ".git").exists():
            found.append(p)
    return found


def _state(checkout, tag):
    lines = []
    for r in _repos_beside(checkout):
        lines.append(f"[{tag}] {r} HEAD={_git(r, 'rev-parse', 'HEAD')}")
        st = _git(r, "status", "--porcelain")
        lines.append(f"[{tag}] {r} status: {st if st else '(clean)'}")
    return "\n".join(lines) + "\n"


def _summary(text):
    hits = [ln for ln in text.splitlines()
            if ln.startswith("=") and any(k in ln for k in (" passed", " failed", " error", "no tests ran"))]
    return hits[-1] if hits else "NO SUMMARY LINE"


def run(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    checkout = Path(argv[0]).resolve()
    log = Path(argv[1])
    rest = argv[2:]
    dash_p, prefixes, pytest_args, threads = False, [], [], None
    i = 0
    while i < len(rest):
        a = rest[i]
        if a == "--P":
            dash_p = True
        elif a == "--pythonpath":
            i += 1
            prefixes.append(str(Path(rest[i]).resolve()))
        elif a == "--threads":
            i += 1
            threads = int(rest[i])
        elif a == "--":
            pytest_args = rest[i + 1:]
            break
        else:
            print(f"run_tests: unknown option {a!r} (pytest args go after `--`)")
            return 2
        i += 1
    if not checkout.is_dir():
        print(f"run_tests: no checkout at {checkout}")
        return 2
    if not any(a.startswith("-r") for a in pytest_args):
        pytest_args = pytest_args + ["-rsf"]
    env = dict(os.environ)
    env["PATH"] = VENV_BIN + os.pathsep + env.get("PATH", "")
    if prefixes:
        old = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = os.pathsep.join(prefixes + ([old] if old else []))
    if threads is not None:
        env.update({k: str(threads) for k in THREAD_VARS})
    cmd = [PY] + (["-P"] if dash_p else []) + ["-m", "pytest"] + pytest_args
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "w") as fh:
        fh.write(f"argv: {sys.argv}\ncmd: {cmd}\ncwd: {checkout}\nPYTHONPATH: {env.get('PYTHONPATH', '')}\n"
                 f"threads per process: {'default' if threads is None else threads}\n")
        fh.write(_state(checkout, "start"))
        fh.flush()
        r = subprocess.run(cmd, cwd=str(checkout), env=env, stdout=fh, stderr=subprocess.STDOUT)
        fh.write("\n" + _state(checkout, "end"))
        fh.write(f"exit code: {r.returncode}\n")
    print(_summary(log.read_text()))
    print(f"exit code: {r.returncode}  log: {log}")
    return r.returncode


def wait(argv):
    log = Path(argv[0])
    bound = float(argv[1]) if len(argv) > 1 else 540.0
    t0 = time.monotonic()
    while time.monotonic() - t0 < bound:
        if log.exists():
            text = log.read_text()
            if any(ln.startswith("exit code:") for ln in text.splitlines()):
                print(_summary(text))
                print([ln for ln in text.splitlines() if ln.startswith("exit code:")][-1] + f"  log: {log}")
                return 0
        time.sleep(WAIT_POLL_S)
    print(f"STILL RUNNING after {bound:.0f} s: {log}")
    return 3


_SELFTEST_TESTS = '''
import multiprocessing as mp

def _child(q):
    q.put(7)

def test_pass():
    assert 1 + 1 == 2

def test_fail():
    assert 1 == 2, __import__("os").environ.get("OMP_NUM_THREADS")

def test_spawn_child():
    ctx = mp.get_context("spawn")
    q = ctx.Queue()
    p = ctx.Process(target=_child, args=(q,))
    p.start()
    assert q.get(timeout=60) == 7
    p.join(60)
    assert p.exitcode == 0
'''


def selftest():
    failures = []
    base = Path(tempfile.mkdtemp(prefix="run_tests_selftest_")).resolve()
    repo = base / "repoA"
    sib = base / "repoB"
    for r in (repo, sib):
        (r / "tests").mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(r)], check=True)
    (repo / "tests" / "test_x.py").write_text(_SELFTEST_TESTS)
    (sib / "tests" / "README").write_text("sibling\n")
    for r in (repo, sib):
        subprocess.run(["git", "-C", str(r), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(r), "-c", "user.email=t@example.invalid", "-c", "user.name=t", "commit",
                        "-q", "-m", "init"], check=True)
    log = base / "logs" / "run.log"
    code = run([str(repo), str(log), "--pythonpath", str(sib), "--threads", "3", "--", "tests", "-p",
                "no:cacheprovider"])
    text = log.read_text() if log.exists() else ""
    checks = [
        ("pytest exit code 1 returned (one failing row)", code == 1),
        ("summary line: 1 failed, 2 passed", "1 failed, 2 passed" in _summary(text)),
        ("START state names the checkout", f"[start] {repo} HEAD=" in text),
        ("START state names the sibling repo", f"[start] {sib} HEAD=" in text),
        ("END state written", f"[end] {repo} HEAD=" in text and f"[end] {sib} status: (clean)" in text),
        ("exit code line written", "exit code: 1" in text),
        ("-rsf added", "'-rsf'" in text),
        ("PYTHONPATH prefix recorded", f"PYTHONPATH: {sib}" in text),
        ("--threads reaches the test process and the log",
         "AssertionError: 3" in text and "threads per process: 3" in text),
        ("one pytest session only — the spawn child did not re-run the suite",
         text.count("test session starts") == 1),
    ]
    checks.append(("--wait returns 0 on a finished log", wait([str(log), "5"]) == 0))
    checks.append(("--wait returns 3 on a missing log after the bound", wait([str(base / "logs" / "absent.log"), "1"]) == 3))
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)
    print(f"selftest: {len(checks) - len(failures)}/{len(checks)} PASS  (scratch {base})")
    return 1 if failures else 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["--selftest"]:
        return selftest()
    if args[:1] == ["--wait"]:
        return wait(args[1:])
    return run(args)


if __name__ == "__main__":
    sys.exit(main())

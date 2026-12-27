---
paths:
  - "**/tests/**"
---
# Test work — discipline (the ONE home of the running law; each repo's baseline = its rules file's TEST TRUTH; the proof catalogue — which tests a change owes · mutants · fixtures · a proof's reach · deriving the set — is the `gate-mutation` skill; law `.claude/rules/rules-files.md`; history: `records/canon/rules_history/test-discipline_{changes,history}.md`)

## Running
- [td-1] Log a run through `records/tools/run_tests.py` (COMMAND SHAPE item 4) and read the log — never piped (SIGPIPE; the git guard denies it); debug one test `-xvs` first (the project's CLAUDE.md).
- [td-2] A WRAPPER'S EXIT CODE IS NOT THE TEST RESULT (`nohup … &` returns 0 at detach) — read the SUMMARY LINE from the log.
- [td-3] The whole suite runs ONCE per GATE, at its final task, by the ENGINEER (whoever last changed a repo owns the one run); per task: the RED + the DERIVED touched-coverage set. A recorded whole-suite / integration run (log + the commit of every repo it ran against + the environment) is CITED, never repeated; a re-run names its reason; the gate's run is green at its FINAL sha — a RED record + a tests-only fix needs the re-run, a GREEN record + a tests-only fix touching no shared helper only that fix's set. Implementers run only the RED check + their task's file (a mutant worker: the rows its brief names, `gate-mutation`); reviewers never run tests.
- [td-4] EVERY measuring run (bed · RED · derived set · mutants · whole suite) runs in a DETACHED worktree at the committed sha, never the checkout being edited; its log records LOCUS + `git status` at start AND end. A run that read a tree edited mid-run is DISCARDED, never argued.
- [td-5] Suites MAY run in parallel on one machine; a red seen under load is re-run alone before calling it real. Timeouts in tests stay LOOSE — for a bound a PASSING row must never reach. A wait a row EXPECTS to expire (a timeout branch, a dead peer, a control that never answers) is set SHORT by the test (≈ 1–2 s), never a production timeout (60 s): tests prove wiring and branching, not patience; a control/mutation run that waits out production timeouts is a test-design defect.
- [td-6] THE BASELINE IS THE REPO'S TEST TRUTH BLOCK (`.claude/rules/<repo>.md`): command · counts at `repo@sha` · named failures/skips. Never re-derive ad hoc; a differing count is a FINDING. Report flags `-rsf` (a second `-r` replaces the first).
- [td-7] Tests pin WIRING, not the quality of a swappable input ("would it change if the data or the trained artifact were replaced?" ⇒ mis-scoped; a number measured on one particular input never enters an assertion — it is a config value with a default, measured in a bed) · a T0 tier runs ALWAYS, WHOLE · a tier over budget is SPLIT, never skipped or moved whole.
- [td-8] Tests are tests, not runs: an outcome a real run reaches only sometimes is made TRUE by a declared input (the outcome true at start) + a CONTROL on the original input that must stay false; what a real run produces belongs to the bed.
- [td-9] A non-vacuity assert reads the MECHANISM's own output, never the raw input (a dead mechanism leaves an input-side assert green); green ≠ the named property (harness reach · isolation-run · regime): the project's CLAUDE.md.
- [td-10] Tests use PRODUCTION config values; after a config change grep tests for old values.
- [td-11] A standing skip hides everything it covers incl. its own justification — re-derive an old skip's CAUSE; expect the rows under a removed skip to FAIL.

## Where a test reads from
- [td-12] A TEST READS THE CODE PRODUCTION RUNS: the canonical module (via the repo's finder or the installed package), never a retired copy or a legacy path; a legacy module's tests retire WITH the module.
- [td-13] A NEW TEST POINTS AT NOTHING OUTSIDE ITS OWN REPO: no `..`-count or `parents[N]` leaving the repo, no absolute path, no sibling folder (another repo's files · `records/`). A file a test needs lives INSIDE the repo in its test-data folder as a COPY — adding a copy needs the CLIENT'S APPROVAL first (which file, its size, why).
- [td-14] THE ONE EXTERNAL LINK a project may rule: large real artifacts a test cannot carry (for example trained models) read from ONE FIXED home outside the repos, through ONE pointer per repo (a config value or env variable — never a path typed into a test); absent ⇒ SKIP with that reason.
- [td-15] A cross-repo pin that must read a sibling is the rare exception: a walk-up on a UNIQUE marker or the installed package, named in the repo's CONTRACTS table.
- [td-16] WORKTREE LOCUS: a run tests its own checkout and, for each other repo, the copy BESIDE it (a worktree set `worktrees/<set>/<repo folder as in repos/>`), else the installed one = the main checkout (each repo's `conftest.py`). A checkout sitting directly in `worktrees/` never looks beside itself. Subprocesses inherit it through PYTHONPATH — a test helper that builds a child env PREPENDS to PYTHONPATH, never replaces it. A cited run's `LOCUS` header must name the combination the work is testing — otherwise the run proves nothing about it.
- [td-17] A failure or skip whose cause is WHERE a file is (a missing path, an old layout, another machine) is a DEFECT, never a named skip: understand what the test is FOR, then bring the file in (approved copy) or fix the test.
- [td-18] Test data is the MINIMUM that proves the property — a few picked records, never a whole store or run folder.
- [td-19] A benchmark tied to an old model or old data: first state its purpose; then either LOCK it with its own in-repo data or re-benchmark on the newest model — never silently repoint.
- [td-20] A test NEVER writes into the repo, its test data, or `testing/` — it works on a `tmp_path` copy.
- [td-21] MODULE-LEVEL SCRIPT CODE (a step of a package's `__main__.py`) has no seam and a source-text pin cannot show a value MOVES: AST-locate the statement (assert it is unique), exec it in a namespace built by exec'ing the module's OWN `Import`/`ImportFrom` nodes, spy by replacing names in that namespace. A row that puts a sibling repo on `sys.path` asserts the imported module's `__file__` lies under the finder's root (a cached same-named package reds or greens it for a locus reason), and puts it there ITSELF — never relying on an earlier test having done so (the file must pass run alone).
- [td-22] Re-ordering a finder or fallback is a DESIGN change: read why the old order existed (its docstrings, its history) and name which unrelated folder could now win.
- [td-23] Cross-machine numbers: structure, keys, strings and ints compare EXACTLY; computed floats at rel 1e-12 (CPU architectures round 1 ulp differently) — a looser tolerance needs the client's ruling. A hash or repr of a set / frozenset is hash-seed dependent: pin a SORTED canonical form and run the digest under ≥ 2 `PYTHONHASHSEED` values.

## No new test owed (CLOSED list)
- [td-24] A rename · a comment · a log wording · a value already pinned by an existing test owes NO new test. Every other change keeps its ONE failing-first test (the RED).

## The proof catalogue — invoke the `gate-mutation` skill (Skill tool) before you
- [td-25] design or run a mutant · build a fixture that must discriminate · state a proof's reach or a bed's bar · derive a touched-coverage or acceptance set — and to decide which tests a change owes beyond its RED (tests by risk) and how a Sonnet worker runs your mutants.

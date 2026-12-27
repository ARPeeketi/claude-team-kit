---
name: audit
description: Adversarial audit — code, branches/merges, specs/plans/documents, quantitative claims/analyses, data, infrastructure. Use when the user says audit, verify, double-check, "are you sure", review — or before any merge, after any multi-file implementation or agent return, before acting on any analysis result, or when any claim needs adversarial scrutiny. The METHOD core; seat procedures = /team-kit:audit-gate (the gate agent) · /team-kit:audit-phase (the PL) · /team-kit:audit-intent (the manager).
argument-hint: "[scope: file | branch | plan/spec | claim/analysis | infra]"
allowed-tools: Read, Grep, Glob, Bash
effort: high
---

# /team-kit:audit — adversarial audit (v4: the METHOD core)

Think as the combined expert in everything the artifact touches: its language and frameworks, its domain,
its numerics and statistics, and this project's own canon and workflows.
**Enforcement honesty: entirely judgment-tier — no hook enforces any check here; the report's mandatory
AUTHORITIES LOADED and NOT CHECKED lines are the self-enforcement (an audit that skipped them is visibly
incomplete, not silently green).**
**Tool scope: allowed-tools excludes Edit/Write — an audit READS and RUNS. The only edits it makes are E.2
mutate/restore pairs (where: E.2b) and its own report/ledger files, through the normal permission flow. An
audit that lands a fix has left its mandate — findings are proposals.**

## Seat / scope router (CLOSED — who runs what, with which procedure on top of this method)
| who | scope | procedure | sections |
|---|---|---|---|
| the gate agent (gate-lead) | the engineer's code-plan (pre-build) · the gate span per task marker · the ARC-CLOSE audit when raised FRESH for it (solo tier) | `/team-kit:audit-gate` (gate) · `/team-kit:audit-phase` (arc) | Posture · Two-pass · area (B/C/D) · §I · E |
| the PL (or the solo's PL half) | the phase span · the whole arc (four-seat tier) | `/team-kit:audit-phase` | Posture · Two-pass · §F · areas · §I · E |
| the manager (or the solo's intent half) | draft-spec premises · the gate plan · the final intent check | `/team-kit:audit-intent` | Posture · Two-pass · §G only |
| ad-hoc / non-role session | any | this file directly | per the scope router below |
Seat rules (files, ledger ownership, rings, waits, the audit UNIT) live in the seat definitions — this file
never restates them.

## Rule zero — authorities, never memory
This skill carries QUESTIONS, never values. Every comparison value is read from an SSOT AT AUDIT TIME — load
the authorities for the scope (targeted §-reads, never whole files) and DECLARE what you loaded in the
report (an audit that skipped its authorities must be visibly incomplete):

| Scope | Load (relevant §§ only) |
|---|---|
| B–D a code area | that area's row in the project's AREA file (`.claude/skills/audit/AREAS.md`: the authorities and the questions per code area) · the repo's `.claude/rules/<repo>.md` + `.dev/` INVARIANTS · the matching GOTCHAS / PITFALLS entries · the ACTUAL configs · any reference implementation (check its vintage vs the claim first) |
| F branch/merge | production-wiring trace · the project's copy/mirror policy (CLAUDE.md) · the branch's own spec/plan · contract-test list |
| G spec/plan/doc | the project's existing-mechanisms catalogue, if it keeps one · its REJECTED list + any "dangerous re-proposals" list · the spec's cited sources · the arc SPEC's `§PHASE<N>` (C/D) when one exists |
| H claims/analysis | the domain canon (relevant §) · the primary measurement file (never a summary of it) |
| A infra | MEMORY.md + its protocol comment · latest session file · the wiring trace |

If this skill disagrees with any of those files, the skill is stale — say so, don't obey it.

## Posture — indiscriminatory by construction
The same standards apply regardless of WHO produced the artifact:
- **My own work (this session):** audit it FIRST and hardest — the common failure is checking every claim
  "except my own." Any finding that implicates my earlier statements gets re-verified before anything else.
  **The auditor who wrote the contract audits the contract first** (v2: the gate agent holds both) — did a
  correct build leave the problem unfixed because the contract missed it?
- **Agent-returned work:** the object is CODE-vs-DESIGN adherence (registries, seams, placement, no invented
  redesign), NEVER green tests. Read the WRITE_TO file in full; re-verify every pointer myself.
- **Parallel-session / sibling-seat work:** every finding re-verified against the tree AS IT EXISTS NOW
  (registry + HEADs first) — branches move mid-audit; a finding correct an hour ago may be stale.
- **The user's claims:** verified against files like anyone else's — the client's own standing instruction
  is that their word is not to be trusted blindly either. Flag respectfully, with evidence.
- **Prior audits (including mine; including a gate agent's rounds when the PL audits the phase):** claims,
  not evidence. An "audited ✓" stamp transfers nothing; spot-verify before building on it.
- **Findings (anyone's, including mine):** consumed by re-reading the ARTIFACT the finding names — never its
  ledger row — and FIRST confirming that artifact is the one that SHIPS (wiring trace / lineage). A correct verification of the wrong artifact is still a failure.
- **A pointer is an instruction to OPEN:** a finding that stopped at a pointer did not read the fact; a
  pointer with no `file#section`, or to a missing target, is itself a finding against the file's owner.
- **A `VERIFIED`-graded contract line found wrong is a finding against its author**, not a build defect.

## Two-pass protocol (mandatory — first passes are historically insufficient)
**Pass 1** produces findings. **Pass 2** audits Pass 1, adversarially:
1. Re-verify each finding's evidence chain (open the cited line NOW; does it say what I claimed?).
2. For each check performed, the four verdicts (E.1): could its evidence even exist · does the feature
   actually work · is the cited coverage the real test, read · did the check RUN.
3. Completeness interrogation: what did I NOT check — which path not enumerated, file not read, modality not
   run, regime not visited? Write the answer down (it goes in the report — silent non-coverage reads as
   coverage). A defect COUNT is itself a trigger: ≥3 defects in one file ⇒ read that whole file end to end.
4. If a finding survives but its ambiguity might be MY misreading: present it as a QUESTION with both
   readings, not as a finding.
Never end at Pass 1. If two framings of the same anomaly have both failed, STOP and ask — do not produce a
third theory.

## Scope router (adaptive — run what matches, never everything)
| Target | Sections |
|---|---|
| Infrastructure docs/configs/status | A |
| Code in one of the project's areas | that area's section (B–D) + I |
| Branch / pre-merge / staged migration / a phase or arc span | F (+ B/C/D for the diff's areas) |
| Spec / plan / contract / code-plan / design doc / any document | G |
| Quantitative claim / analysis / measurement / data | H |
| Agent return | Posture rules + the dispatched task's area section |
Always: Posture · Two-pass · E · Report format.

## A. Infrastructure
Line-by-line against reality: every path exists; every status claim checked against files/git;
contradictions between documents; volatile facts (HEADs, "currently running") re-verified now or carrying
their re-verify command; backup sync state. Directory layout LIES about production — route "what runs"
questions through the wiring trace, never the tree.

## B–D. The project's code AREAS (the project writes these; this file carries only what holds for all of them)
A project names its code areas (for example: a core library · a service layer · a command-line tool)
and keeps, per area, the AUTHORITIES to open and the QUESTIONS to ask in `.claude/skills/audit/AREAS.md`.
The questions are the area's known failure shapes — signs and conventions, shapes and types, the
data chain unbroken end to end, what is ACTUALLY wired versus what compiles, guards and fallbacks,
generated files current and never hand-edited. An area with no entry is audited from its repo rules file and
`.dev/` INVARIANTS, and the report says so under NOT CHECKED. For every area:
- **Paired paths, every claim:** loop AND batched · base AND inherited · one run mode AND the other ·
  serialize AND restore. A property verified on one path is a property of that path.
- The code path ACTUALLY used is read, never the comment that describes it; compiling ≠ wired.
- Architecture contracts (call counts, ordering, who owns a state), not just parity — green parity ≠ correct
  architecture.

## F. Branch / pre-merge / staged migration / span audits
- **Per intermediate commit, not end state — for a staged migration whose intermediate state ships:** does the
  existing suite pass HERE? For staged plans: model the disk/memory state at each
  stage boundary.
- **Both passes:** change-first ("is this diff correct?") AND code-first ("what does this change make
  POSSIBLE elsewhere?") — they find disjoint defect sets; the least-tested path gets the hardest look.
- **`git worktree list` per affected repo BEFORE any merge** — `main` held by ANY worktree, or the main checkout
  left on another branch, blocks the merge (git refuses a second checkout of a branch; an arc branch checked out
  in the arc's worktree set does NOT block merging it into `main`), and worktrees are invisible in `git branch`. Recovery ladder: `git -C <wt> switch --detach` →
  `worktree remove [--force]` → delete dir + `worktree prune`.
- **Cross-repo checklist:** every maintained copy of a file synced with its source, file by file (a frozen
  snapshot is never synced, merged into, or verified) · generated files regenerated if ANY edit touches what
  they are generated from (provenance staleness needs no copied-line change) · contract/pinned tests green ·
  every new config key reaches the code that consumes it · deploy-parity list current · HEAD notes in MEMORY
  marked volatile.
- **Suite discipline:** per task RED + the derived touched-coverage set; the full suite ONCE per gate at its
  final task, by the engineer, vs the rules-file TEST TRUTH baseline; every count carries its BASE SHA; the
  module RAN (a module-level skip collects zero) · a recorded whole-suite / integration run (the commit of every
  repo it ran against + the environment) is CITED, never repeated; a re-run names its reason (`/team-kit:audit-phase` step 4).
- **WORKTREE LOCUS (the law: `.claude/rules/test-discipline.md`; per repo: the locus line of its rules-file
  TEST TRUTH):** a run tests its OWN checkout and, for every other repo, the copy BESIDE it (a worktree set
  `worktrees/<set>/<repo folder as in repos/>`), else the installed one = the main checkout; a checkout sitting
  DIRECTLY in `worktrees/` never looks beside itself (its neighbours there are unrelated worktrees) — it gets the
  main checkouts, so a lone worktree tests only its own repo's change. So an audit worktree
  is a SET holding EVERY repo the check needs, each `--detach` at the commit under audit, and every cited run
  QUOTES its `LOCUS` header line (run WITHOUT `-q` — quiet mode hides the line); a `LOCUS` naming a copy you did
  not mean ⇒ the run proves nothing — classed
  LOCUS, never a finding: fix the set and re-run.
- **Before a DEPLOY or an ARC CLOSE — the TASK × EVENT LIFECYCLE MATRIX per task type the span touches**
  (a queued job · a worker · a long run …): rows = the task's origins/states, columns = every event the task type can meet (for example segment
  end · job end · drain/release · stop/crash · an input change · set-aside · closed); each cell =
  `file:line` + disk result + next step; two outcomes, no outcome, a lost or doubled task = a FINDING; a fix
  found from ONE path is run through the table before it ships. For a STAGE-THEN-APPLY design the rows include every re-run /
  never-entered / never-promoted path of the producer, each naming who deletes the staging.
- **Settled means settled for the DURATION — and for the MACHINE:** hash/HEAD watchdog before AND after any
  long run (a tree that moved mid-run measured nothing); a timing-sensitive suite measured while other
  suites run concurrently on the same machine is a tree that moved under you — re-measure sole-occupancy
  before reporting any red.
- **Final/whole-scope audits: run the CROSS-CUTTING RULE SWEEP** — every rule the spec states GLOBALLY gets
  verified globally; per-task scoping does not transfer to a rule. **A
  requirement row dispositioned "every gate" is a GLOBAL rule swept at ARC scope — a rule scoped per gate is
  verified by nobody at scope**. The arc sweep also covers what no phase owned: every touched
  repo's rules file carries NO status / ACTIVE-ARC / merged / previous-baseline line · every
  gate's `docs-impact:` across ALL phases traced to its destination FILE · every `standing docs falsified`
  line closed · `records/TODO.md` sections the arc SHIPPED moved to DONE.
- **Docs TRUE (whole-arc):** `.dev/` stamps == the merged HEAD; no `.dev/` row contradicts the branch; every
  `docs-impact:` line closed.
- **Fan-out is allowed for READS, never for the verdict:** per-commit walks and adversarial-verify panels
  may run as locator agents or a Workflow pipeline (client opt-in); spot-verify every pointer; the verdict
  is the seat's alone.
- Findings re-dated: verified against the tree at REPORT time, not discovery time.

## G. Spec / plan / contract / code-plan / document audit
- **Anchors:** every line-number/quote re-derived against the CURRENT repo (anchors rot two independent
  ways); navigate by symbol + quoted text.
- **Premises:** every factual premise verified against code; read the full execution path BEFORE assessing the design built on it. A plan/contract
  against a PACKAGE is audited first for whether it CITES the package's own invariant/architecture file
  (e.g. `.dev/INVARIANTS.md`) by number — an uncited invariant is an unread one; a prep trace is an
  anchor list, never an architecture.
- **The intent artifact:** a plan or contract NAMES the intent artifact it was written against (SPEC §0 ·
  SPEC §PHASE<N>), by path and section — one that cannot has not read one.
- **Existing-mechanism check:** for EVERY proposed mechanism in the class recover/resume/re-dispatch/retry/
  gate/mark — assume it exists and go find it (the project's existing-mechanisms
  catalogue, if it keeps one). The same for PROCEDURES
  (copy-sync/deploy/regeneration/preflight): the owner is a skill in `.claude/skills/`, and a user-invoked skill is
  never pre-empted by a plan.
- **The discrimination question that matters most:** could a CORRECT implementation of this contract leave
  the ORIGINAL PROBLEM unfixed? Ask it of every contract before any other check. Its mirror: could a WRONG
  implementation satisfy every stated field?
- **Purpose-vs-workflow:** audit against what the thing is FOR in the user's actual workflow (SPEC §PHASE<N> C/D
  when one exists), not only against the records that introduced it — a guard that fires on NORMAL
  operation is a bug; an optional mode's absence is a configuration, not an event; a mechanism with no
  purpose line may not be called dead, a leak, a gap or a defect.
- Every retry/dispatch/marker edge: NAME its terminating condition — unnameable = the bug.
- Every deletion: enumerate the call's SIDE EFFECTS, not just its stated purpose.
- Harness/E2E specs: the termination predicate must encode the STATED role (N cycles, the named property) —
  not the first milestone; content assertions, not order-blind artifact counts; a harness workaround that
  substitutes a production object is a BUG REPORT, not a fixture.
- For every proposed GUARD/gate over a duplication or coupling: **price REMOVING the duplication FIRST** —
  the answer may be "cannot", but "nobody asked" is not "cannot".
- **Graded lines:** a `VERIFIED` line is checked at its cited commit/location; wrong ⇒ a finding against its
  author; a `RULED` line is checked against the ruling's verbatim entry; a `MY READ` line is a hypothesis.
- **Test proportionality (external codebases):** tests are behavioral AND no more numerous than a
  contributor to that codebase would write (~2 per new-or-modified file; measure the host register first).
- Documents citing scratchpad/tmp evidence: flag for evidence-graduation.

## H. Claims / analysis / data audit
- **Every statistic: name its reduction, axis, and scope BEFORE judging it** (mean-of-std vs std-then-max;
  signed mean vs mean of the absolute value; per-window argmax vs threshold gate). A number is defined by its
  reduction, not its name.
- **Identity check first:** before attributing any trend to the model or the mechanism, ask whether a conservation
  law or construction identity FORCES it (a slope of exactly 1 is the warning). Nested regressors cannot fail — demand
  additive shares on one common external denominator; two "independent" fractions summing to exactly 1 is
  one number, not corroboration.
- **Positive control MANDATORY for every new diagnostic** — a diagnostic that cannot go red on a known-bad
  case measures nothing.
- **Regime conversion before comparison:** a loss across the boundary of its two regimes, normalized vs raw
  percentages, different fit windows/vintages — convert, then compare; never compare as printed.
- **Environment pin:** before discarding a hypothesis on local evidence, pin the SERVER/package version; a local green refutes
  nothing until versions match.
- **Data semantics:** containers in a data file ≠ records (count the records); where a dataset came from and
  under which settings is checked before two sets are compared; a set known to be bad is never loaded.
- **Claims vs canon:** derive from the project's domain canon, not from the field's textbook default (the
  field's vocabulary regenerates textbook errors); literature attributions read from the actual source
  definition before naming; honest-negative flags respected (don't cite what doesn't exist).
- Numerical verification of closed forms against the actual implementation beats any argument about them.
- **Log lines are evidence of an event, never its definition**: open the function that PRINTS the line — what it counts, when it fires, what resets it · a
  log ENDING is not the present — the gap to now is data · a run boundary inside a log says nothing about
  what survived on DISK — establish disk state from disk · a stream written by MORE THAN ONE process is
  unattributable without a discriminator (job-id range, pid, tag) — find it before drawing any conclusion.

## I. Where bugs actually live (apply to every code audit — every real bug in the dual audits was
failure-path/degenerate-input/parity, never happy-path)
1. `all([])`/`any([])` on possibly-EMPTY collections; side effects on empty results.
2. Durable write not followed by atomic status write → crash-window duplication/overwrite.
3. Config key read with a DISABLING default and never added to the config → silently dormant.
4. A fix applied to one site, not its siblings; a fix landed in the dead branch of an if/else.
5. Cross-branch parity (two backends, two run modes) and cross-environment (local/remote, ThreadPool/subprocess,
   signal handling).
6. Guards: never stricter than the guarded function's own accept-list (enumerate it) · a check inside a
   skip-gate can never fail (SKIP ≠ FAIL exit codes) · fires-on-normal-operation = bug.
7. Cross-repo/file contracts: verified by ACTUAL KEYS on producer AND consumer, pinned by a key-list test — a
   spec field with no consumer at implementation time silently vanishes.
8. A cost/budget guard that derives its estimate from anything but the SAME variable it feeds to the guarded
   call is decorative — the two can silently diverge.
9. **A gate over a KEY SET that iterates a literal list copied from prose** (a CLAUDE.md shorthand, a spec
   table) instead of asserting the REQUIRED set from the producer — the wrong names report `<absent>`
   forever while the gate stays green.
10. A parameter default or `.get(key, DEFAULT)` duplicating a value whose SSOT is a config field —
    correct the day it is written, silently wrong the day the SSOT moves (a hard-coded time limit is the archetype);
    the fix is a two-path binding test, not a comment.
11. A race guard that covers only the LAST check — it must cover the FIRST per-item read (probe: move one listed
    item between listing and processing).
12. A file written in one mode and read in another — for each file the change WRITES, list every reader and run it
    in every mode (and a restart in each); such a file is a paired path.

## E. Verification discipline (governs all sections)
1. **Four verdicts per check:** evidence can exist (grep the PRODUCER of every marker) · the feature actually
   works (artifacts as ground truth) · coverage citations name the real test, READ · the check RAN to
   completion — an errored check is not a check.
2. **Mutation-verify** every guard/test assessed or written: break the guarded line → RIGHT test red →
   restore. **Mutate AND restore through the Edit tool only** (blind rewrites are hook-denied); a script that
   must write writes to a NEW path, never over its input; a restore is verified by BYTE-EQUALITY with the
   original (a gate mutant in a worktree: `gate-mutation`'s `status` + `hash-object` check against HEAD) — a check
   an EMPTY file satisfies is not a check. A stayed-green counts ONLY once the mutation is PROVEN
   APPLIED (mutated line printed from disk + imported module's `__file__`). Conditional guards: mutate BOTH
   directions.
2b. **Copies/worktrees obey the LOCUS LAW (G-20):** created by ABSOLUTE path (worktrees → ONE folder
   `worktrees/<arc>-g<N>-<seat>/<repo folder>` — outside an arc `worktrees/<purpose>/<repo folder>` — holding
   every repo the check needs, each `--detach` at the SHA under check; copies → `tmp/`); every command names its path (`git -C <abs>`/absolute args
   — never the shell's inherited cwd); any run you will cite prints its resolved locus into the evidence (a suite
   log's `LOCUS` header line, quoted);
   `realpath` for path comparisons (symlinked temp paths give false confirmations); REMOVED + pruned when the
   round ends. **After ANY destructive or sandbox-escaping act** (rm, worktree remove, sandbox override,
   permission escalation) the report states what was CHECKED to confirm only the intended target was
   affected — the exact command, remaining-tree evidence, counts — never a restatement of intent. (A GATE SEAT
   never overrides a sandbox refusal or escalates a permission at all — its definition's NEVER list; for a seat
   this line covers `rm` and `worktree remove` only.)
2c. **A RED mutation can masquerade as a REFUTATION exactly as a green one masquerades as coverage.** Name
   the DIMENSION the finding is about and mutate THAT; a red arriving from a different branch or dimension
   refutes nothing.
3. **The harness must REACH the code under test** (fakes actually consulted; bash builtins; patched symbols
   not modules); after editing any fixture: run that test IN ISOLATION. A GATE or verification must
   EXECUTE THROUGH the production resolution/wiring chain — agreeing with a same-named value computed
   beside it proves nothing (client-ruled: a check that does not run through the real wiring has no point).
4. **Regime placement:** mechanism tests live in the regime where the mechanism matters; RED must fail for
   the RIGHT reason — wrong-reason failure = STOP, the fixture drifted.
4b. **The fixture must be able to DISCRIMINATE the mutation.** A mutation that cannot change the result on
   this fixture proves nothing, and reads identically to a vacuous test. Two shapes, each seen twice: a
   **self-inverse** structure (a 2-cycle permutation) makes an INVERTED mapping coincide with the correct
   one; an **AND-guard** needs one fixture per conjunct (a fixture missing BOTH signals stays green when
   either conjunct alone is removed). Before trusting a stayed-green, ask what the fixture would have to
   look like for this mutation to show — and build that one.
4c. **Impact is REACHABILITY, never cell counts.** Never quantify blast radius by sweeping a cartesian
   product of state axes: the denominator is your own axis choice (adding an axis "doubles" it) and most
   cells are combinations the code cannot produce. Enumerate the WRITERS of each field and ask which states
   they can actually leave behind — the reachable cases ARE the blast radius.
4d. **A test that owns a ROW asserts that row's grade; only a test that owns the whole REPORT asserts the
   report-level predicate.** A report-level `… is False` is a claim about EVERY row any group emits —
   permanently fragile, flippable by a neighbour task's new row. The asymmetry is exact: `is True` paired with a row-level
   assertion is fine; a bare `is False` asserts about rows the test does not own.
5. **SURFACE ≠ PRODUCER — never reason from an artifact's surface (its text, a match, a value, a summary, a
   row, a pointer) in place of its PRODUCER, SCOPE, or OWNER.** One family, many faces, each one line: · a
   grep LOCATES; only reading CONCLUDES — comments/docstrings are CLAIMS, "fixed in <commit>" is verified on
   the ACTIVE path, and a claim about a SECTION requires OPENING it (a content grep can report a live section as absent; the reading is yours) · a clean pattern/control result
   is a claim about its REACH, not the content (E.10) · a LOG LINE is evidence of an event — the code that
   prints it is its definition (§H) · a RETRACTION bounds a REGION, opener AND closer, and names what
   survives — adjacency is not scope, and
   **a retraction invalidates every claim that DEPENDED on the retracted one, not only those that mentioned it
   (dependency, not copy — walk the dependents)** ·
   a PROCEDURE has a skill owner, a mechanism a catalogue entry (G) · a prep TRACE is an anchor list, never
   an architecture (G) · an OBSERVED VALUE is not a structure (E.12) · a check written as a SUBSTRING cannot
   tell code from prose about code — state the PROPERTY and check by AST or at runtime · a POINTER is not the fact — open the target (Posture).
6. **>2 failed attempts/framings on one question → STOP, ask the user.** Never a third theory.
7. **Never assert a fact about the USER's client or environment** (prompts shown, dialogs, what they saw) —
   you cannot observe them; report what the tool RETURNED, else ask or mark UNVERIFIABLE. The user-side
   special case of E.8. A claim about the harness UI is the client's to state.
8. **The adjacent-verification failure — reproducing a symptom does not validate the explanation attached
   to it.** State the claim, then name the observation that would be FALSE if the claim were wrong — and
   make THAT observation. A check that would pass under both the claim and its negation has verified
   nothing. Applies hardest to environment claims, which feel like facts and are usually inferences. The
   commonest auditor failure; its faces, each looking like diligence at the time: a wrong-scope grep · a
   vacuous fixture probe · an adopted diagnosis reported as "reproduced" · a config value checked against
   spec but never asked what it DOES. **A probe that changed TWO things at once has verified nothing about
   either; change ONE and re-run before naming a cause**. **A measured contradiction that the
   working explanation cannot account for is never closed by a plausible story — it stays an OPEN row and
   blocks every design resting on it until a probe of the EXACT production failure mode settles it; "settled
   to source" includes proving that code path is the one production runs**.
   **Before raising any doubt or "first-day check": search the record** (sessions · ESTABLISHED · DEPLOY_STATE
   · plans · `records/canon/`) and cite the search and its reach (three recurrences ⇒ a hook nudge is owed).
9. **A standing skip decays into scenery — re-derive its CAUSE before treating it as settled.** A skip hides
   whatever it covers, INCLUDING its own justification; a skip reason older than a few sessions is a claim,
   not a fact. When a skip is removed, expect the tests underneath to fail — they have never run.
10. **Verify PLACEMENT, never the count — a tally is a claim about content and must be checked as one.** The
   shapes to recognize: a "no open findings" header above a table that still has open rows · a stale status board · an import sweep that counts an import sitting inert inside a docstring · a "zero remain" detector blinded by its own pattern. Corollary: **a clean result from a pattern or a control is a claim about ITS
   reach, not about the content** — loosen the pattern and re-run before declaring zero; a control is a
   control only for the shape it observes. **A total is never typed:** any cited tally is produced by
   WALKING the ids, assigning each to exactly one class, and letting the sum FALL OUT — verified
   programmatically (no dupes, no missing, no extras).
11. **A guard inherits the premise of the thing it guards — audit the premise separately.** Green proves the
   guard is consistent with its premise and NOTHING about the premise: a test can be correct,
   discriminating and mutation-proven and still be wrong because its subject's assumption was never
   audited. So for every guard/invariant/fixture, name the design decision it rests on and audit THAT — a
   guard cannot fail in the direction of its own premise. This applies to the PROTOCOL's own premises
   (protocol §PREMISES) exactly as to code.
12. **Anchor to STRUCTURE, never to observed values — and pin CALIBRATIONS, never KNOBS.** A test may assert
   that a config EXISTS and holds a SANE value; it may NOT constrain WHICH value, nor a RELATIONSHIP between
   two client-owned values — anchor to the structure that would break (the call, the seam, the wiring). A
   guard that fires on a legitimate configuration is I.6's bug in another coat. The discriminator is WHOSE WORD MAKES THE NUMBER: a
   CALIBRATED value (measured/derived) WANTS loud-on-change and may be pinned by equality;
   a CLIENT KNOB wants silent-on-retune and is pinned only by presence + sane bounds.

## Report format
Three buckets, always: **CORRECT (verified)** · **QUESTIONABLE (with both readings + what would decide)** ·
**WRONG (with evidence)**. Then: **NOT CHECKED** (explicit — from Pass 2 step 3). Severity per finding:
CRITICAL / BUG / INCONSISTENCY / PERFORMANCE / SAFETY / MISSING, each as `[SEV] §X — claim · File:line ·
Expected (SSOT ref) · Found · Impact · Fix`. Findings carry ids (`F-n`); a report is a round (`R-m`) appended
under the gate-file discipline (protocol §15) where one applies — never edited after; status lives in the
file's HEAD (a gate: `GATE_g<N>` HEAD; arc rows: `SPEC §LEDGER`), never in the round. **Every verified claim
names its DEPTH (located · resolved · followed-to-producer · measured) and its INSTRUMENT**
(`.claude/rules/verification-depth.md`); severity claims carry the same depth discipline — an alarm is a
claim. Facts and inferences SEPARATED; unverified inferences marked UNVERIFIED and never promoted to findings
or premises.
**A DESIGN FORK SURFACED BY THE AUDIT IS THE DELIVERABLE — present it as a DECISION, not prose.** When
verification shows the planned fix is one of several defensible options (or is wrong), stop reporting and
ask: state each option as an end-to-end NARRATIVE — one item's life through the
system, in the client's terms — with the concrete consequence of each. Branch numbers, flag names and
state-machine shorthand are NOT a question a decision can be made from. Recommend one,
and say plainly when the recommendation is a reversal of your own earlier one and why.
**AUTHORITIES LOADED** (mandatory line): list every SSOT document/§ actually opened during this audit — a
domain audit with no canon section listed, or a plan audit with no mechanisms-catalogue line, is
announcing its own gap. End: counts (walked, never typed) + Production-ready YES/NO (or Merge-ready /
Claim-stands).

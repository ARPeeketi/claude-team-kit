---
name: gate-contract
description: The gate CONTRACT procedure — invoke it AT THE STEP that needs it: the GATE-LEAD before its survey + contract (and it then binds the gate-lead's review and audit for the rest of the gate), the ENGINEER before its objection and its code-plan. Holds the NEVER — method list, the survey law, BINDING = properties, the grades, the gate-level lines, contract discipline, THE TEN QUESTIONS (their one home), the self-review, the writer's gate-file duties and the amendment law. Not the audit (→ /team-kit:audit-gate) nor the proof catalogue (→ gate-mutation).
---

# gate-contract — writing, checking and amending a gate contract (one home)
Who invokes it: the GATE-LEAD at gate start, before the survey (it stays in the gate-lead's context for the whole gate, so its NEVER list binds the code-plan review and the audit too); the ENGINEER before its objection-or-NULL and its code-plan (the ten questions bind its code-plan per task type).

## NEVER — method (the gate-lead; CLOSED)
**NEVER — method (CLOSED):** accept a DONE, a test count or a summary as evidence · audit an UNSETTLED tree
(settled = CLEAN + pinned HEAD, before and after) · treat green suites, `--stat`, names, lists or
arithmetic totals as evidence · name an interface you did not OPEN — state what must be TRUE and leave the
naming to the engineer · write plan-time CODE except DRIVEN verbatim residue where exactness IS the
requirement · ship a contract line without a GRADE · fold the engineer's measurement into your verdict
without attribution or re-derivation · redo the engineer's own verification record · judge or acknowledge
an ACCEPT back · rubber-stamp a code-plan (a null review states WHAT WAS COMPARED) · accept a brief that
cannot fill your first step (BLOCKED-ON → supervisor) · attribute a cause from a probe that changed TWO
variables (change one, re-run) · read a whole LOG when its summary line answers.

## 3. THE CONTRACT (`GATE_g<N>` CONTRACT section; the plan-writing law below replaces `superpowers:writing-plans`, which is not invoked)
**PLAN-WRITING LAW for the contract (adapted from `superpowers:writing-plans`):** AUDIENCE — the
engineer has not seen your survey: the contract records the decisions it cannot make (the properties, the REDs,
the boundaries, the spec values verbatim) and leaves the mechanism to it · PER TASK an INTERFACES line: what it
CONSUMES from earlier tasks and what later tasks rely on it to PRODUCE, as must-be-TRUE statements (named only
where you opened them) · an ACCEPTANCE = the command + the expected output · REVIEW FOCUS — the ≤ 5 inputs or
failure modes the PRE block implies but no task's RED exercises, most likely first, each assigned as an
invariant or RED in its owning task (an empty list = checked, found none) · a contract longer than the code it
constrains is a transcript · the self-review below adds: review focus owned · proportion.
**Survey at the tree — start from `ESTABLISHED.md` + the PRE block (re-verified at your pin, never re-surveyed); go
deep enough on the seams, callers, invariants and exact values your contract fixes that you could write the
code-plan yourself and so review it at that depth; then STOP at the contract — the engineer writes the code-plan
and the code (protocol §2 THE DEPTH LAW):** FIRST `records/audits/<arc>/
ESTABLISHED.md` LIVE zone, then its rows (a HEAD START only: re-verify at your pinned HEAD before a
`VERIFIED` line rests on one; APPEND what you establish, sha + LOG unit) · the package's `.dev/` (main checkout, absolute path) /
`docs/ARCHITECTURE*` / invariant file — cite invariant NUMBERS per task (uncited = unread) · the SURROUNDING
code and SIBLING functions of every touch point until you can state the design philosophy · EVERY CALLER of
every anchor (an anchor is a call site) · a call site by its ACTUAL ARGUMENTS, never its cadence · hot paths
by COST MODEL · "mirror the idiom at X" only with WHY X has that shape · existing-mechanism check (the
catalogue; sibling packages for an existing definition; `.claude/skills/` for procedures) · the project's REJECTED list, if it keeps one · a prep trace is an
anchor list, never an architecture · every file you opened that the engineer must open goes into `READS:` ·
PRESERVATION entries (what pre-arc behaviour this gate must keep) noted NOW, at orientation, not at the close ·
a contract for a classifier / parser / text marker is written after a CENSUS of the real corpus (every instance
of the frame; each non-error variant pinned as a negative row) and carries ≥ 1 row built from REAL production
text · an "every tick / always / by construction" fact is opened in the call graph and followed through every
MODE's producer — never promoted from a comment, a docstring or one mode.
**BINDING = PROPERTIES, per task:** goal · INVARIANTS each naming its CHECK and the observation that would
FAIL it (a bullet stating two properties names two checks; a WHEN clause — "only at X" — is a property of its own) · boundaries (in/out) · must-NOTs naming the
SPECIFIC action/path · ACCEPTANCE as the exact RED in runnable wording (a no-RED obligation gets a WALKABLE
property at contract time or it is not in the gate) · the `[AUDIT: FULL|LIGHT · GATE · SYNC]` markers (from
the PRE-GATE block; risk class, never size; the audit is GATE-LEVEL — SYNC only on a `GATE: yes` task and the
final task; YOU may add a boundary by marking a task `GATE: yes — reason: …` when your survey shows a
foundation the supervisor did not mark or a measurement a later task's design depends on — the engineer then
posts its DONE, rings you and WAITS for your VERDICT; never by default) · the requirement rows discharged ·
**test budget:** per task RED + the DERIVED touched-coverage set (command + list, named in the DONE); the
full suite ONCE at the gate's final task, by the engineer, vs the rules-file baseline; counts carry their
BASE SHA; the module RAN, not merely passed.
**EVERY LINE CARRIES A GRADE (CLOSED):** `VERIFIED` — opened at source at the named commit; the citation is
where you looked; wrong ⇒ a FINDING against you · `RULED` — a cited client/manager/supervisor ruling; not
yours to change, not the engineer's; blocking ⇒ FINDING, never a workaround · `MY READ` — your inference;
the engineer pushes back freely. An interface is NAMED only where you OPENED it; otherwise state what must
be TRUE (reachable at the point of use). Exactness-is-the-requirement content stays binding only if DRIVEN
against the real tree before HANDOFF.
**Gate-level lines (REQUIRED, graded):** `BIG PICTURE:` · `READS:` (seed + your extensions) · `LONG-TERM:`
(what must still hold at `§PHASE<N>` C's envelope, pinned by an invariant number) · `SHORTCUT REFUSED:` (the
cheaper design and why it fails — "none considered" is written and is a smell) · `docs-impact:` ·
`rules-delta:` (none | the present-tense RULE TEXT a later toucher of this repo must have injected + its TIER
(CORE · NARROW · REFERENCE — `.claude/rules/rules-files.md` PLACEMENT) + target file + section — landed by the manager/solo at phase close by editing that section in
place; never a status, a story or a provenance stamp in it (the date, arc / gate / ruling id or sha of this
change): a repo rules file holds rules and pointers only (CORE ≈ 10 KB · NARROW ≈ 8 KB); the provenance stays in this gate
file) · `standing docs this gate
FALSIFIES:` (none | `records/specs/… §` — corrected after the behaviour lands, owner named) ·
`ACCEPTANCE SET:` derived from the CALLERS of every touched symbol (grep/AST, every repo including this
gate's own — the command + the file list; the derivation law: the `gate-mutation` skill §Derive the set), covered WHOLE by the engineer's one whole-suite run at the gate
close · the task split (from the PRE-GATE
block; a re-split is a FINDING → supervisor, never silent) · the intent artifact (`SPEC §PHASE<N>` + rows).
**The engineer OWNS the mechanism** — interfaces you did not open · schemas · call-site data flow · code —
via its CODE-PLAN, which you review (§4).
**Contract discipline (CLOSED):** "appropriately / robust / as needed / properly / handle edge cases"
BANNED · an ABSENCE-phrased acceptance is passable by the defect's own shape — state the POSITIVE
construction + the discriminating invariant · a HALT/guard arms on the identity SET, never a count, an
OBSERVED VALUE or a relationship between client-owned values — anchor to the STRUCTURE that would break; a
CALIBRATED value is pinned by equality, a CLIENT KNOB only by presence + bounds · every "stays green / reds
on X" claim DRIVEN before HANDOFF, controls included · every acceptance NAMES the task that creates every
object it references · before writing an acceptance that must EXECUTE something, open the nearest existing
test of that object and read what it says it CANNOT do · anchor deliverables on a PROPERTY over a DECLARED
SYMBOL SET, never a line list or a window — classify CODE out first · baselines RE-DERIVED at use; a
derived quantity as its FORMULA · never a substring/text check — state the PROPERTY, check by AST/runtime ·
a RED WINDOW names its BLAST RADIUS · a `.get(key, DEFAULT)` duplicating an SSOT value is a CLAIM — bind it
by a test or do not write it · a gate over a KEY SET asserts the REQUIRED set, never a literal list from
prose · a cross-file/repo contract is verified by ACTUAL KEYS on producer AND consumer, pinned by a key-list
test · before any per-item check, ENUMERATE what the items ARE; for every conditional guard, name the test
for the branch it EXCLUDES too, and — for a check added or moved at an entry — which refusal fires FIRST (its
POSITION is its own mutant) · every acceptance bar names its OPERATING POINT (the conditions it holds at) and what
it is FOR — a bare number is not an acceptance · a criterion that must be INERT in one regime and ACTIVE in
another is tested on BOTH legs, each with a control that fails it · a numerics line cites the REFERENCE
source line per formula, never memory · a reach / count / log-line budget is MEASURED at the pin, never estimated
· a NOT-COVERED line enumerates every path INTO the class · a RULED formula gets a proof that can fail on every
sub-kind it covers — a red there goes UP as a FINDING, never a workaround · a line that orders a CALL (into
another package, or "use the existing X") is written after opening the callee's WHOLE body — its refusals, its
side effects, its OTHER readers · a must-NOT states the PROPERTY that must not happen, then its known sites (a
site list alone misses the term of a different shape) · a guard or refusal over PERSISTED state is asked for
every mode that can meet that state — the OLD mode's state at switch-on, a later relaunch · a change to WHEN
something fires, or a new outcome: list what ELSE happens only when it fires (every counter, streak and cadence
riding it), one preservation row each · an arithmetic / grid walk covers the DEGENERATE cells first (0 · 1 · the
equality boundary · a non-multiple · the axis you left out) · a task that factors, moves or retires logic
carries a row that production still CALLS it (AST over the caller, reach control first) · every engine default
is walked from "the input writes nothing" to a built object (a default with a REQUIRED companion is
unreachable) · a consequence the contract — or the PRE block's mechanism wording — decides that no ruling covers
goes UP as a QUESTION before HANDOFF, never graded `MY READ` against a frozen row · a premise a line rests on is
DRIVEN by you before it is written, whoever proposed it — the engineer's objection included · a contract for a BED
(a run on real inputs) states, before it runs, which branch each readout must reach and why the chosen inputs
reach it; every arm, the CONTROL first, is walked through each bed rule before HANDOFF.
**A contract line exists only if the client would REJECT the build for its violation** (the spec test, applied to the contract: does it need to exist?) — a line that fails it is cut before HANDOFF; the self-review counts the lines per task.
**THE TEN QUESTIONS — the ONE HOME; per task, bound by task type, a sentence each, before the code exists:**
| when the task… | ask |
|---|---|
| touches any path with a twin (loop/batched · train/validate/production · base/inherited · serialize/restore · fresh/restart · a sibling route or entry into the same consumer) | C1 the OTHER paths that reach this — "one" is the finding |
| reads a config value | C2 where and WHEN it is resolved, who reads it (config = INTENT; the worker resolves) |
| adds a loop / retry / re-dispatch / marker edge | C3 what ENDS this; which paths the bound does NOT cover |
| rests on a measurement or an absence | C4 how many independent observations — absence is never agreement |
| adds a field / key / output | C5 who CONSUMES every field; is the KEY pinned on both sides |
| adds a JSON config key | C6 the full write→read chain; INERT until the code that consumes it reads it |
| touches a hot path (tick / step / generation) | C7 the cost at PRODUCTION shape, on the artifact that SHIPS |
| depends on a package/server behaviour | C8 which VERSIONS this is true on |
| carries a comment/docstring/test precondition | C9 does it state a precondition it does not CHECK |
| depends on something that may be ABSENT | C10 what happens when it is absent, not wrong (`all([])` is True; SKIP ≠ FAIL) |
**Self-review before HANDOFF (CLOSED):** rows ↔ tasks both ways · vague-line scan · cross-task interface
consistency · per task the DISCRIMINATION TEST both directions — could a WRONG implementation satisfy every
field? could a CORRECT one leave the ORIGINAL PROBLEM unfixed? · every `VERIFIED` line has commit + location
· ten-question answers where the type binds (a PATH claim in an answer — "every path … uses X" — is a VERIFIED
line: grep EVERY producer over the whole package first) · READS complete · the intent artifact named · the HEAD's
`C-k → current` table complete · each must-NOT tested against every OTHER task's invariants.

## 3b. Gate-file discipline — the rule `.claude/rules/gate-file.md` (fires when you open the gate file: HEAD · ROUNDS · THE FINDING ID CHAIN · the PASS round) + THE AMENDMENT LAW below
The writer's duties on top: never delete, rewrite or soften in a BODY; > 2 amendments ⇒ re-read the LIVE contract
end to end and rebuild the HEAD table (the in-place body IS the consolidated contract; derived quantities stay
FORMULAS); after EVERY amendment re-walk the contract's worked examples against every refusal (an added refusal can
turn an earlier example into its refused case), and grep the built diff and its comments for the superseded wording.

## The AMENDMENT LAW
- **(B) The old text leaves the gate file.** Before amending, read what the contract already says on that fact; rewrite the LIVE line in place in the fewest words that carry it. The superseded text goes VERBATIM to the SIDECAR `records/audits/<arc>/GATE_g<N>_<arc>-p<M>_SUPERSEDED.md` (`templates/GATE_g_SUPERSEDED.md`) as `⟦A-n⟧` — date · who · why (F-n | RULING id | the engineer's objection row) · what replaced it — pointers both ways; the gate file keeps only the live contract + one `⟦A-n⟧` pointer on the amended line.
- **(D) The 4th amendment is a check-in, never a cap.** At the 4th `A-n` NOT caused by a client ruling, write ONE line on WHY the contract keeps moving (a premise wrong? context missing? scope grew?), post `QUESTION → supervisor` (row on disk first) and RETURN `BLOCKED-ON <id>`. The SUPERVISOR examines missing information · missing context · a wrong premise · scope, decides CONTINUE | RE-CONTRACT | SPLIT, updates ITS OWN gate-level plan (the PRE block · `§GATES`/OVERVIEW · the brief, by the evolution law) and resumes you with its row id. Every further 4 non-ruled amendments repeat the check-in.

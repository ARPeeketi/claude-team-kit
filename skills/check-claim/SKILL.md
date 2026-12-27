---
name: check-claim
description: Verify a single quantitative, statistical or mechanistic claim before it is stated, written into a doc, or acted on — reduction/axis/scope naming, identity-first check, domain-canon derivation, numerical toy verification, both-paths, version pinning. Use for any single claim about a model, a measurement or an analysis; for FULL adversarial audits use /team-kit:audit (§H) instead.
---

# /team-kit:check-claim — one claim, checked properly (lightweight; /team-kit:audit §H is the full mode)

Run the checks that MATCH the claim's type; report which ran and which were skipped-with-reason.

## 1. Name the statistic before judging it
Reduction · axis · scope, explicitly (mean-of-std vs std-then-max; signed mean vs mean of the absolute value;
per-window argmax vs threshold gate). A number is defined by its reduction, not its name.
Two statistics compared → SAME reduction on SAME denominator, or no comparison.

## 2. Identity check FIRST
Before attributing any trend to the model or the mechanism: does a conservation law or a construction identity
FORCE it? A quantity defined as the complement of another cannot fail to track it; nested regressors cannot
fail; two "independent" fractions summing to 1 are one number. If an identity forces it, the claim is about
the CONSTRUCTION, not the system — say so.

## 3. Derive via the project's canon, not the textbook prior
If the project keeps a domain canon (its validated deviations from the field's textbook defaults), load the
relevant section and check the claim against the entries it touches; check the project's list of rejected
approaches before proposing anything it already ruled out.

## 4. Numerically verify closed forms
A 10-line toy against the actual implementation beats any argument.
Toy must use the REAL code path (import the module), not a re-derivation of it.

## 5. Positive control (mandatory for any NEW diagnostic)
A diagnostic that cannot go red on a known-bad case measures nothing. Build the known-bad case.

## 6. Regime conversion before comparison
A loss across the boundary of its two regimes · normalized vs raw · different fit windows or data vintages —
convert, then compare; never compare as printed.

## 7. Both paths
The claim holds where it was checked: verify loop AND batched · base AND inherited ·
one run mode AND the other · serialize AND restore, for whichever pairs the claim's code touches.

## 8. Environment pin
Before discarding a hypothesis on local evidence: pin server/package versions.
A local green refutes nothing until versions match.

## 9. Sources
Literature attributions read from the ACTUAL source definition before naming;
honest-negative flags respected; data semantics checked (groups in a file are not samples).

## Output
**VERIFIED / REFUTED / UNDECIDED(+what would decide)** · checks run vs skipped-with-reason ·
if the claim survives and is load-bearing: route it (the canon / the project's parameter table / its rules history) and
graduate its evidence to `evidence/<arc>/` (project root, never records/) — never leave it in a scratchpad. Role arcs:
canon and parameter writes are the MANAGER's — a downstream session sends a FINDING up the chain instead.

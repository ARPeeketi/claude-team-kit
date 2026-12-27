# Glossary

Every coined word is defined here once. The rules and skills use these words without re-explaining them.

## The work

| Word | Meaning |
|---|---|
| client | The human who owns the work. States wants, rules on open questions, approves merges and pushes. |
| arc | One branch's lifecycle: spec → phases → whole-arc audit → acceptance → merge. |
| phase | A client-scoped increment inside an arc. The lifetime unit of the manager and the phase-lead. |
| gate | The unit of contract, audit and context inside a phase. The lifetime unit of the gate-lead and the engineer. |
| task | One build step inside a gate (`T-k`), with one acceptance RED. |
| RED | The check that must be seen to fail, for the right reason, before the code that makes it pass is written. |

## The team

| Word | Meaning |
|---|---|
| seat | One of manager, phase-lead (PL), gate-lead, engineer, or solo. |
| supervisor | A seat that raises gate agents: the phase-lead, or the solo. |
| gate seat / gate agent | The gate-lead or the engineer of one gate. |
| worker | A smaller-model sub-agent given one bounded task under `/team-kit:dispatch-agents`. It stops after the task and cannot spawn agents. |
| raise | Start a gate agent for a gate. |
| CONTINUED / FRESH | Whether a gate agent carries its context over from the previous gate or starts new. |

## The files

| Word | Meaning |
|---|---|
| records | The project's documentation repo: specs, plans, gate files, seat files. Local; sessions never delete from it. |
| SPEC | The arc's design document: properties the client would reject the build for violating. |
| overview | The phase-lead's phase plan: requirement → gate map, gate schedule, a PRE and a POST block per gate. |
| brief | The per-gate orientation the supervisor assembles for both gate seats. |
| contract | The CONTRACT section of `GATE_g<N>`: the gate-lead's graded, binding properties for the gate. |
| gate file | `GATE_g<N>`: the contract and the audit rounds of one gate, in one file. |
| code-plan | `CODEPLAN_g<N>`: the engineer's binding plan of mechanism, task by task. |
| ESTABLISHED | The arc's append-only ledger of established facts (`E-n`). A head start, re-verified before use. |
| seat file | The one file a seat keeps per lifetime unit: its status, its messages out, its log. |
| evidence | Run output that backs a claim. Lives in `evidence/<arc>/`, never in `records/`. |

## Inside a seat file

| Word | Meaning |
|---|---|
| HEAD | The one-screen status region, replaced in place. |
| DISTILLATE | A supervisor's region of conclusions, folded from the log. |
| OUTBOX | The append-only list of rows addressed to other seats. One line and a pointer each. |
| cursor | How far a seat has read in another seat's OUTBOX. Set at the raise. |
| LOG | Append-only bounded units. |
| unit | A bounded `⟦id⟧ … ⟦/id⟧` block, indexed. Cited as `file#⟦id⟧`. |
| drain | Read a source seat's OUTBOX from the cursor to its head, act from the file, advance the cursor. |

## Talking between seats

| Word | Meaning |
|---|---|
| doorbell | The only content of a message between seats: `<arc> · <id> · <TYPE>`. The substance is in the file. |
| ring / rung | Send a doorbell / a row for which a doorbell was sent. |
| typed return | A gate agent's return: `STEP DONE`, `BLOCKED-ON <id>`, `PARTIAL`, or `VERDICT`, plus a pointer. |
| finding | A defect, `F-n`, raised in an audit round and followed through a fix-task `FT-n` to a closing round. |
| ruling | A client decision, recorded with the client's words verbatim. |

## Marks

| Mark | Meaning |
|---|---|
| `VERIFIED` / `RULED` / `MY READ` | The grade on a contract line: opened at source · a quoted client ruling · the author's inference. |
| `GATE: yes` | A task whose verdict the engineer waits for before the next task. |
| `SYNC` | A boundary where a DONE is posted. |
| `PARALLEL-OK` | Two gates ruled independent enough to run at the same time. |
| `SUPERSEDED` / `⟦A-n⟧` | The appendix holding old text verbatim after an amendment, with pointers both ways. |
| TEST TRUTH | Per repo: the suite command, counts at a commit, named failures and skips. Kept in that repo's rules file. |
| rung (sync rung) | A sync point at which a seat reconciles its files: a gate close, a phase close, a `/team-kit:checkpoint` checkpoint. The context-usage thresholds (80, 90, 95 percent) that call for a checkpoint are rungs too. Not to be confused with "rung" as the past tense of ring, below. |

# claude-team-kit

**A team for Claude Code that checks its own work, inside guardrails.** Let Claude plan, build and verify on its
own across several repositories and many sessions — without letting it sign off its own work, lose the thread, or
do damage you cannot undo.

> **Version 0.1.** Read "Who it is for" first: this is the heavy, careful option, not the fast one.

## Who it is for

This costs a lot of tokens. It is for when being wrong costs more.

- **For:** people on the large plans who run Claude Code for days or weeks on a real codebase — several
  repositories, research or scientific software, anything where passing tests are not proof.
- **Not for:** quick fixes, prototypes, one-file scripts, or small plans. A full gate runs two top-model agents
  with large context, plus workers.

## What is different

General-purpose skills give you a good workflow for one feature in one session. This is a protocol with a record.

| | General skills | claude-team-kit |
|---|---|---|
| **Who checks the work** | the agent that wrote it, or a reviewer reading its summary | a different agent, which wrote the contract before any code existed and audits the committed code — never the builder's report |
| **What counts as proof** | the tests pass | every "verified" names how deep it looked and with what; counts are walked, not typed; tests are mutated to prove they can fail |
| **Who decides** | the agent fills the gaps | only you rule on scope; your words are recorded verbatim; a decision that is in no file does not exist |
| **What is left behind** | code and a plan | a records repository: spec, contracts, audit rounds, evidence — each line of code traceable to your words |
| **What can go wrong** | whatever the agent can run | the sandbox is on, destructive git is denied, push and merge always ask, records are never deleted |
| **Time and size** | hours, one repo, one context | weeks, several repos; gates sized in measured tokens; any role restarts from its files |

## What you get

1. **You can leave it on auto.** Shell commands run in the sandbox; writes outside the project are blocked;
   `git restore`, `checkout`, `reset --hard`, `clean` and force-push are denied; push and merge ask you every
   time; the auto-mode rules forbid deleting records or anything outside the throwaway folders.
2. **Nothing is done on the builder's word.** One agent builds. Another wrote the contract first, reviews the
   plan before code exists, and audits the result in a separate checkout.
3. **Nothing is lost.** Every role keeps its state in files of a fixed shape. After a compaction, a crash or a
   week away, it resumes with "continue from your files".
4. **You stay the client.** The spec is agreed with you first; open questions come to you with options; the
   merge is yours.

## How the work is shaped

- An **arc** is one piece of work, start to merge: spec → phases → audit → acceptance → merge.
- A phase is cut into **gates**. A gate is the unit of contract, build and audit.

| Role | Kind | Does |
|---|---|---|
| solo | your session | runs the whole arc with you and raises the two gate agents for each gate — the default |
| gate-lead | agent, per gate | surveys the code, writes the gate's contract, reviews the engineer's plan, audits the build |
| engineer | agent, per gate | objects to or accepts the contract, plans the code, builds, fixes — the only role that writes code |
| manager, phase-lead | two sessions | replace the solo on large arcs: one holds the spec and talks to you, one plans and supervises |
| locator, implementer, reviewer | workers | read-only search · one fully prescribed edit · code checked against design |

### One gate, start to finish

1. The solo writes the gate's PRE block in the plan: the goal, the tasks, one failing test per task.
2. It writes one brief and raises a gate-lead and an engineer.
3. The gate-lead reads the code and writes the **contract**: properties that must hold, each graded as verified,
   ruled by you, or its own reading.
4. The engineer objects or accepts, then writes the **code-plan**. The gate-lead reviews it before any code exists.
5. The engineer builds task by task: failing test, code, passing test, commit.
6. The gate-lead **audits** the committed code against its own contract and specifies fix-tasks for what it finds.
7. The solo reads the gate's diff itself, records what the gate taught, and closes it.

Mechanical work does not pay for all of this: a small gate runs with the engineer alone and a check by the solo.

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

Then, in a session started in your project folder:

```
/team-kit:setup
```

`setup` shows what it will create, waits for your go, then creates the folder layout and a local records
repository and copies the rules files, templates, protocol and tools into the project. It overwrites nothing. It
ends by giving you one command that installs the settings file (the sandbox and auto-mode rules); a session does
not write its own settings.

## What you need

- A recent Claude Code (the roles message each other and schedule their own wake-ups).
- The `superpowers` plugin, declared as a dependency.
- The top model with the large context window for the two gate agents. The sizing numbers (plan a gate for
  500–600k tokens, raise a hand at 900k) assume a 1M window. They are in one place, `PROTOCOL.md` §16.
- Python 3 for the git guard and the two tools.

## The safeguards in this version

| Safeguard | How | State |
|---|---|---|
| Git guard | a plugin hook, active wherever the plugin is enabled; self-test in `hooks/selftest.sh` | shipped |
| Sandbox, write block outside the project | `project/starters/settings.json` | shipped as a starter; you install it |
| Auto-mode rules (records never deleted, no recursive delete outside `tmp/` and `worktrees/`, no unapproved push or merge, no remote servers) | the same settings file | shipped as a starter |
| One level of sub-agents below the gate agents | the same settings file | shipped as a starter |
| File-system fence, brief checker, session registry, stop-state and compaction checks | hooks in the author's setup | **not in this version** — the skills mention them; here those lines are instructions, not enforcement |

## Skills

| Skill | Use it to |
|---|---|
| `/team-kit:setup` | prepare a project folder, once |
| `/team-kit:solo-arc` | run any change to a repo, from a one-gate fix to a multi-phase feature |
| `/team-kit:manager`, `/team-kit:phase-lead` | run a large arc as two sessions (three or more phases, more than one repo's design) |
| `gate-plan`, `gate-contract`, `gate-mutation` | the methods the roles load at their step: writing the gate plan, writing and amending a contract, deciding and running the tests a change owes |
| `/team-kit:audit` | audit code, a branch, a spec or plan, or a quantitative claim, adversarially |
| `/team-kit:audit-gate`, `audit-phase`, `audit-intent` | the gate-lead's, the phase-lead's and the manager's audit procedures on top of `audit` |
| `/team-kit:dispatch-agents` | decide whether to delegate, write the brief, check what comes back |
| `/team-kit:checkpoint` | prepare files before a compaction and rebuild context from them after one |
| `/team-kit:save-session` | close a session: complete the record, route what was learned, commit |
| `/team-kit:arc-prep` | establish the facts of a problem area before a spec exists |
| `/team-kit:check-claim` | check one quantitative or mechanistic claim before stating it or acting on it |

## What a project looks like after setup

```
<project>/
  repos/             your code repositories, one folder each
  records/           a local git repo: specs, plans, gate files, session files, templates, the protocol
  evidence/          run output that backs a claim, per arc
  tmp/  worktrees/   the only places a session may delete from
  .claude/rules/     the rules files from this plugin, plus one <repo>.md per code repo
  .claude/settings.json   the settings starter, installed by you
```

## What a project adds

The protocol is domain-free. A project brings its own layer, private if it wishes: a rules file per code repo
(its test command and its traps), and where useful a domain canon, a parameter table for values the client has
ruled, server facts, a deploy checklist, and the audit questions for each code area
(`.claude/skills/audit/AREAS.md`). Each is optional; the skills say what to do when one is missing.

## Not here yet

- The remaining hooks (see the table above).
- A worked example arc, and a table of what a gate costs in tokens.
- A `doctor` skill to check an existing setup.

## Reading order

`docs/GLOSSARY.md`, then `project/PROTOCOL.md`, then `skills/solo-arc/SKILL.md`. The skills are dense on purpose:
one rule per line.

## License

MIT.

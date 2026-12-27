# claude-team-kit

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A63D2)
![version 0.1.0](https://img.shields.io/badge/version-0.1.0-informational)

**The agent that builds never grades the build.**

A team for Claude Code that checks its own work, inside guardrails. One agent writes down what "correct" means
before any code exists. Another builds. The first one then audits the commits, re-running the proof itself.
Everything is kept on file, and the dangerous commands stop and ask you, even on auto mode.

> Most skills make Claude faster. This one makes Claude's work checkable.

![A real session on a toy repository, replayed and shortened](docs/demo.gif)

## Use as much of it as you need

| | What you get | Cost |
|---|---|---|
| **Just the guard** | Install the plugin and do nothing else. Destructive git is refused; push and merge always ask you. | none |
| **Single skills** | `/team-kit:audit` for an adversarial review, `/team-kit:check-claim` before you trust a number, `/team-kit:dispatch-agents` for briefs that sub-agents cannot wander from. | normal |
| **The full team** | `/team-kit:solo-arc`: spec, contract, build, audit, records. For work that runs for days. | high: see "Who it is for" |

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
/team-kit:setup
/team-kit:solo-arc <what you want built>
```

## One request, start to finish

The request, on a toy repository: *"add one small function with its first pytest test, and record the test
command."* What the kit did with it, from the files it left behind:

| | |
|---|---|
| **Asked you, as separate questions** | the scope · freeze the spec and plan · build · (merge would be a fourth) |
| **Wrote the requirement in your words** | *"one pytest test that fails if the function is wrong"*, with how it would be proven |
| **Found a hole before any code** | the second agent noticed that a test on one input pair would pass an `add` that always returns 5, and the gap stayed on the record |
| **Proved the test can fail** | it failed before the function existed, and against four wrong versions: product, difference, only `a`, only `b` |
| **Did not take "done" on trust** | the auditor re-ran the failing test itself at the earlier commit and read all the run logs |
| **Left behind** | a spec, a contract, two audit rounds, 7 run logs, 1 commit touching 2 files |
| **Cost** | the two agents' context reached about 150k and 170k tokens, for one line of code |

That last row is the honest part. For one line of code this is absurd. For a week of work across several
repositories, where a wrong result with green tests costs you days, it is the point.

## What is different

There are thousands of skills. Almost all of them give Claude a better workflow for one feature in one session.
This is a protocol with a record.

| | Workflow skills | claude-team-kit |
|---|---|---|
| **Who checks the work** | the agent that wrote it, or a reviewer reading its summary | a different agent, which wrote the contract first and audits the committed code, never the builder's report |
| **What counts as proof** | the tests pass | every "verified" names how deep it looked and with what; counts are walked, not typed; tests are run against wrong code to prove they can fail |
| **Who decides** | the agent fills the gaps | only you rule on scope; your words are recorded verbatim; a decision that is in no file does not exist |
| **What is left behind** | code and a plan | a records repository: spec, contracts, audit rounds, evidence, with each line of code traceable to your words |
| **What can go wrong** | whatever the agent can run | the sandbox is on, destructive git is denied, push and merge always ask, records are never deleted |
| **Time and size** | hours, one repo, one context | weeks, several repos; gates sized in measured tokens; any role restarts from its files |

**Isn't this just…**

- **…spec-driven development?** The spec is one file of five. What is new here is who checks it: a second agent
  bound by a contract it wrote before the code, and an audit that re-derives the evidence.
- **…a sandbox?** A sandbox contains damage. It says nothing about whether the result is right. This kit turns
  the sandbox on and then spends its effort on correctness.
- **…sub-agents with roles?** Roles are easy. The protocol between them is the work: what each may write, how
  they hand over through files, what counts as a return, when one must stop and ask.
- **…`superpowers`?** It builds on it. The engineer works test-first with it, and the planning skills here are
  adapted from it.

## What you get

1. **You can leave it on auto.** Shell commands run in the sandbox. Writes outside the project are blocked.
   `git restore`, `checkout`, `reset --hard`, `clean` and force-push are denied. Push and merge ask you every
   time. The auto-mode rules forbid deleting records or anything outside the throwaway folders.
2. **Nothing is done on the builder's word.** One agent builds. Another wrote the contract first, reviews the
   plan before code exists, and audits the result in a separate checkout.
3. **Nothing is lost.** Every role keeps its state in files of a fixed shape. After a compaction, a crash or a
   week away, it resumes with "continue from your files".
4. **You stay the client.** The spec is agreed with you first, open questions come to you with options, and the
   merge is yours.
5. **It gets better with use.** Every session writes what it learned into an improvement queue, and wants into
   one TODO file. An upkeep session turns the lessons you approve into rules for your project. The third time the
   same lesson shows up, it asks for a mechanism (a test, a structure, a hook) and not another line of advice.

## Who it is for

The full team costs a lot of tokens. It is for when being wrong costs more.

- **For:** people on the large plans who run Claude Code for days or weeks on a real codebase: several
  repositories, research or scientific software, anything where passing tests are not proof.
- **Not for:** quick fixes, prototypes, one-file scripts, or small plans. A full gate runs two top-model agents
  with large context, plus workers. The kit says so itself: on the toy example its own plan noted that two agents
  on one tiny function "will cost far more than the code warrants".

If that is not you, the guard and the single skills in the table at the top still are.

## How the work is shaped

```
 you (the client)
   │  say what you want · rule on every open question · approve the build · approve the merge
   ▼
 solo session ── writes the spec with you, plans the gates, supervises, reads every gate's diff itself
   │
   ├── gate-lead  (agent)  reads the code → writes the CONTRACT → reviews the plan → AUDITS the commits
   │        ▲  │
   │        │  ▼            they talk through files, never through chat
   └── engineer   (agent)  objects or accepts → plans the code → builds it → fixes what the audit finds
```

- An **arc** is one piece of work, start to merge: spec → phases → audit → acceptance → merge.
- A phase is cut into **gates**. A gate is the unit of contract, build and audit.

| Role | Kind | Does |
|---|---|---|
| solo | your session | runs the whole arc with you and raises the two gate agents for each gate (the default) |
| gate-lead | agent, per gate | surveys the code, writes the gate's contract, reviews the engineer's plan, audits the build |
| engineer | agent, per gate | objects to or accepts the contract, plans the code, builds, fixes; the only role that writes code |
| manager, phase-lead | two sessions | replace the solo on large arcs: one holds the spec and talks to you, one plans and supervises |
| locator, implementer, reviewer | workers | read-only search · one fully prescribed edit · code checked against design |

### One gate, step by step

1. The solo writes the gate's PRE block in the plan: the goal, the tasks, one failing test per task.
2. It writes one brief and raises a gate-lead and an engineer.
3. The gate-lead reads the code and writes the **contract**: properties that must hold, each graded as verified,
   ruled by you, or its own reading.
4. The engineer objects or accepts, then writes the **code-plan**. The gate-lead reviews it before any code exists.
5. The engineer builds task by task: failing test, code, passing test, commit.
6. The gate-lead **audits** the committed code against its own contract and specifies fix-tasks for what it finds.
7. The solo reads the gate's diff itself, records what the gate taught, and closes it.

Mechanical work does not pay for all of this: a docs or rename gate runs with the engineer alone and a check by
the solo.

## Install and set up

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

That is all the guard and the single skills need. For the full team, in a session started in your project folder
(a plain folder with your repositories under `repos/`):

```
/team-kit:setup
```

`setup` shows what it will create, waits for your go, then creates the folder layout and copies the templates,
protocol and tools into `records/`. It overwrites nothing. It ends by giving you a short block of commands to
paste into a terminal: they install the rules files and the settings file and start the local records
repository. A session does not write into its own `.claude` folder.

### What you need for the full team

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
| File-system fence, brief checker, session registry, stop-state and compaction checks | hooks in the author's setup | **not in this version**: the skills mention them; here those lines are instructions, not enforcement |

The git guard applies to every project where the plugin is enabled: there, Claude is told to use `git switch`
for branches and an inverse edit to undo a file, never `git checkout` or `git restore`.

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
| `/team-kit:upkeep` | process the improvement queue and the TODO: turn approved lessons into rules for your project |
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

## Questions

**Why so many approvals?** Scope, build and merge are separate decisions, and the kit never lets one yes cover
two. On a one-function change that feels slow. On a week of work it is what stops a wrong assumption from being
built.

**Can I use it without the 1M context window?** The roles will work; the sizing numbers will not fit. Lower them
in `PROTOCOL.md` §16 and expect smaller gates.

**The skills are dense. Is that on purpose?** Yes: one rule per line, written for the agent that has to follow
them. Start with `docs/GLOSSARY.md`, then `project/PROTOCOL.md`, then `skills/solo-arc/SKILL.md`.

**What does a project add?** A rules file per code repo (its test command and its traps), and where useful a
domain canon, a parameter table for values you have ruled, and the audit questions for each code area
(`.claude/skills/audit/AREAS.md`). All optional; the skills say what to do when one is missing.

## Status and roadmap

Tried from a plugin install on a toy repository: the install, `setup`, the git guard, and one whole gate — spec,
plan, the approvals, raising the two agents, the contract, the code-plan review, the build, the audit and the
supervisor's own read of the diff. The merge and the arc close were not run in that trial. The protocol itself
has been in daily use on a multi-repository research codebase.

Next:

- the remaining hooks (fence, brief checker, session registry, stop-state and compaction checks);
- that trial as a full worked example in `examples/`, and a table of what gates cost in tokens;
- a `doctor` skill to check an existing setup.

## Feedback

If you run Claude Code on a real codebase for days at a time, open an issue and say where this breaks for you.
That is the most useful contribution right now.

## License

MIT.

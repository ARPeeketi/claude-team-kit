# claude-team-kit

**A team for Claude Code that checks its own work, inside guardrails.**

Let Claude plan, build and verify on its own, across several repositories and many sessions, without letting it
sign off its own work, lose the thread after a compaction, or run a command you cannot undo.

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
/team-kit:setup
/team-kit:solo-arc <what you want built>
```

> Version 0.1 · MIT · a Claude Code plugin. It uses a lot of tokens on purpose; read "Who it is for".

![A real session on a toy repository, replayed and shortened](docs/demo.gif)

## The idea in one picture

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

The agent that builds never grades the build. The agent that grades wrote down what "correct" means before any
code existed.

## What it looks like

A real request, on a toy repository: *"add one small function with its first pytest test, and record the test
command"*. Before any code, the kit wrote a spec with three requirements. This is one of them:

| id | property | source | how it is proven |
|---|---|---|---|
| R-2 | toy has one pytest test, which passes on the correct function and **fails when the function returns a wrong result** | the client's words: "one pytest test that fails if the function is wrong" | the test run against a deliberately wrong function |

Three things to notice. The requirement quotes the user, word for word. "It has a test" was not accepted: the
test has to be shown to fail. And the plan that followed says how: the test must fail before the function exists,
and against four wrong versions of it.

Then it asked, as three separate questions and never as one: may I freeze the spec, may I build, may I merge.

And when the session tried a push:

```
Hook PreToolUse:Bash requires confirmation for this command:
`git push` requires the user's explicit approval every time.   [plugin:team-kit]
```

## What is different

General-purpose skills give you a good workflow for one feature in one session. This is a protocol with a record.

| | General skills | claude-team-kit |
|---|---|---|
| **Who checks the work** | the agent that wrote it, or a reviewer reading its summary | a different agent, which wrote the contract first and audits the committed code, never the builder's report |
| **What counts as proof** | the tests pass | every "verified" names how deep it looked and with what; counts are walked, not typed; tests are mutated to prove they can fail |
| **Who decides** | the agent fills the gaps | only you rule on scope; your words are recorded verbatim; a decision that is in no file does not exist |
| **What is left behind** | code and a plan | a records repository: spec, contracts, audit rounds, evidence, with each line of code traceable to your words |
| **What can go wrong** | whatever the agent can run | the sandbox is on, destructive git is denied, push and merge always ask, records are never deleted |
| **Time and size** | hours, one repo, one context | weeks, several repos; gates sized in measured tokens; any role restarts from its files |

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

This costs a lot of tokens. It is for when being wrong costs more.

- **For:** people on the large plans who run Claude Code for days or weeks on a real codebase: several
  repositories, research or scientific software, anything where passing tests are not proof.
- **Not for:** quick fixes, prototypes, one-file scripts, or small plans. A full gate runs two top-model agents
  with large context, plus workers. The kit says so itself: on the toy example above, its own plan noted that two
  agents on one tiny function "will cost far more than the code warrants".

## How the work is shaped

- An **arc** is one piece of work, start to merge: spec → phases → audit → acceptance → merge.
- A phase is cut into **gates**. A gate is the unit of contract, build and audit.

| Role | Kind | Does |
|---|---|---|
| solo | your session | runs the whole arc with you and raises the two gate agents for each gate (the default) |
| gate-lead | agent, per gate | surveys the code, writes the gate's contract, reviews the engineer's plan, audits the build |
| engineer | agent, per gate | objects to or accepts the contract, plans the code, builds, fixes; the only role that writes code |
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

Mechanical work does not pay for all of this: a docs or rename gate runs with the engineer alone and a check by
the solo.

## Install and set up

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

Then, in a session started in your project folder (a plain folder with your repositories under `repos/`):

```
/team-kit:setup
```

`setup` shows what it will create, waits for your go, then creates the folder layout and copies the templates,
protocol and tools into `records/`. It overwrites nothing. It ends by giving you a short block of commands to
paste into a terminal: they install the rules files and the settings file and start the local records
repository. A session does not write into its own `.claude` folder.

### What you need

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

**Why so many approvals?** Spec, build and merge are three decisions, and the kit never lets one yes cover two.
On a one-function change that feels slow. On a week of work it is what stops a wrong assumption from being
built.

**Can I use it without the 1M context window?** The roles will work; the sizing numbers will not fit. Lower them
in `PROTOCOL.md` §16 and expect smaller gates.

**Can I take only parts of it?** Yes. The git guard works alone (enable the plugin, use nothing else). So do
`/team-kit:audit`, `/team-kit:check-claim` and `/team-kit:dispatch-agents`.

**Does it replace `superpowers`?** No, it builds on it: the engineer works test-first with it, and the planning
skills are adapted from it.

**What does a project add?** A rules file per code repo (its test command and its traps), and where useful a
domain canon, a parameter table for values you have ruled, and the audit questions for each code area
(`.claude/skills/audit/AREAS.md`). All optional; the skills say what to do when one is missing.

## Status and roadmap

Tried from a plugin install on a toy repository: the install, `setup`, the git guard, and one whole gate — spec,
plan, both approvals, raising the two agents, the contract, the code-plan review, the build, the audit (which
re-derived the failing test itself and read all six run logs) and the supervisor's own read of the diff. For a
one-line function the engineer used about 150k tokens and the gate-lead somewhat more than 100k: that is the
fixed cost of a gate. The protocol itself has been in daily use on a multi-repository research codebase.

Next:

- the remaining hooks (fence, brief checker, session registry, stop-state and compaction checks);
- a full worked example arc in `examples/`, and a table of what a gate costs in tokens;
- a `doctor` skill to check an existing setup.

## Feedback

If you run Claude Code on a real codebase for days at a time, open an issue and say where this breaks for you.
That is the most useful contribution right now.

## Reading order

`docs/GLOSSARY.md`, then `project/PROTOCOL.md`, then `skills/solo-arc/SKILL.md`. The skills are dense on purpose:
one rule per line.

## License

MIT.

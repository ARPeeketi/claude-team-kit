# claude-team-kit: the guide

The [README](../README.md) says what this is and who it is for. This page explains how it works and how to use
it.

## The idea

You are the client. You say what you want, you answer questions, and you approve the big steps.

Claude works as a team of three. Each one plans at its own level, and each plan is checked by someone else.

```
 you
   │  say what you want · answer questions · approve the plan, the build and the merge
   ▼
 the planner: your own Claude session (called "solo" in the skills)
   │  writes the overall plan with you · splits the work into steps (called "gates")
   │  watches the two agents · reads every result itself before moving on
   │
   ├── the lead: an agent (called "gate-lead")
   │     writes what must be true when the step is done (the "contract")
   │     checks the builder's detailed plan before any code · checks the finished code after
   │
   └── the builder: an agent (called "engineer")
         writes the detailed plan for the code · writes the code · fixes what the lead finds
```

| Plan | Written by | Checked by |
|---|---|---|
| The overall plan and the steps | the planner, with you | you |
| What must be true for one step (the contract) | the lead | the builder, who may object, and the planner |
| The detailed plan for the code | the builder | the lead, before any code is written |
| The code | the builder | the lead, then the planner, then you at the merge |

The two agents send each other only short signals ("your turn"). The work itself is passed through saved files,
so nothing is lost.

## A few words you will see

| Word | Meaning |
|---|---|
| **arc** | One piece of work, from the first request to the merge. |
| **gate** | One step of an arc: agree, build, check. Big work has several gates. |
| **spec** | The short written plan you approve before anything is built. |
| **contract** | What the gate-lead writes before the build: the things that must be true when the work is done. |
| **audit** | The gate-lead's check of the finished code against its own contract. |
| **records** | A folder where all of this is saved. |

## The roles

| Role | What it is | What it does |
|---|---|---|
| solo | your own Claude session | Runs the work with you and starts the two agents for each gate. This is the normal way. |
| gate-lead | an agent, one per gate | Reads the code, writes the contract, checks the engineer's plan, checks the finished code. |
| engineer | an agent, one per gate | Plans the code, writes it, fixes problems. It is the only one that changes your code. |
| manager and phase-lead | two sessions | For very large work, these two share the solo's job. |
| locator, implementer, reviewer | small helper agents | Find things in the code, make one exact edit, or compare code with the plan. |

## One gate, step by step

1. Your session writes down the goal of the gate and one test that must fail before the work and pass after it.
2. It starts a gate-lead and an engineer.
3. The gate-lead reads the code and writes the contract.
4. The engineer reads the contract. It can object. Then it writes its plan for the code.
5. The gate-lead checks the plan. No code is written until it agrees.
6. The engineer builds: a failing test first, then the code, then the passing test.
7. The gate-lead checks the finished code against the contract. If it finds problems, the engineer fixes them.
8. Your session reads the changes itself, notes what was learned, and closes the gate.

Small, simple changes (fixing text, renaming) skip most of this. The engineer does them alone and your session
checks.

## What you get

1. **You can let it run.** The git guard stops commands that throw work away, and asks before every push and
   merge. With the settings file from setup, commands also run inside Claude Code's sandbox and cannot write
   outside your project.
2. **Nobody marks their own work.** One agent builds. A different one decides what "correct" means and checks
   the result.
3. **Nothing is lost.** Every agent saves where it is. If a session ends, or Claude's memory of the conversation
   is cut short, it reads its files and carries on.
4. **You stay in charge.** The plan is agreed with you. Open questions come to you. The merge is yours.
5. **It learns.** Each session writes down what went wrong or could be better. Now and then you run
   `/team-kit:upkeep`, look at the list together, and turn the good ideas into rules for your project.

## Setting up the whole team

The safety guard and the single skills need nothing more than the install.

For the whole team, your project should be a plain folder with your code repositories inside a folder called
`repos`. Start Claude in that project folder and type:

```
/team-kit:setup
```

Setup first shows you what it will create and waits for your "go". It makes the folders and copies the templates
in. It never replaces a file that is already there. At the end it gives you a few commands to paste into a
terminal yourself. Those install the rules and the settings, because Claude should not change its own settings.

Then ask for something:

```
/team-kit:solo-arc <what you want built>
```

It will start with questions and a short plan for you to approve. It will not start with code.

### What you need

- Claude Code 2.1.314 or later. Older versions ignore the setting that stops writes outside the project.
- The `superpowers` plugin. It is installed with the kit. If it is missing, run
  `/plugin install superpowers@claude-plugins-official`.
- macOS or Linux. It was tested on macOS; Windows is not tested.
- For the two agents: the strongest model, with the large (1 million token) context window.
- Python 3. The test tool is for Python projects that use pytest, with a `.venv` in the project folder.

### Your project after setup

```
<your project>/
  repos/             your code, one folder per repository
  records/           plans, contracts, check results, session notes
  evidence/          saved output from test runs
  tmp/  worktrees/   scratch space; in auto mode, the only places Claude may delete from
  .claude/rules/     the rules the agents follow
  .claude/settings.json   the safety settings, installed by you
```

## The safety parts in this version

| Safety part | How it works | In this version? |
|---|---|---|
| Git guard | Runs before every command. Blocks git commands that throw away uncommitted work, and every force push. Asks before push and merge. Also blocks test output piped through `head`, `tail` or `grep`. | Yes. Works as soon as the plugin is installed. |
| File guard | Runs before every command. Blocks `rm -rf` and `find … -delete` outside the throwaway places (`tmp/` and `worktrees/` in the project, the system temp folders, cache folders). Blocks any delete under `records/`, and moving a record out of it. Deleting single files by name elsewhere is allowed. | Yes. Works as soon as the plugin is installed. |
| Sandbox, and no reading or writing outside the project | A settings file. It also stops a failed command being tried again outside the sandbox. | Yes. You copy the file in during setup. Needs Claude Code 2.1.314 or later. |
| Rules for unattended ("auto") mode: never delete records, never delete outside the throwaway places, never push or merge without you, never log in to other machines | Your own user settings (`~/.claude/settings.json`). Auto mode does not read these rules from a project. | Yes, after you run the script setup gives you. The rules then apply in all your projects. |
| Context meter | Runs after every step an agent takes. Tells the agent how many tokens it has used, so it can hand over before it is full. It never blocks anything. | Yes. Works as soon as the plugin is installed. It depends on details of Claude Code that may change; if no reading arrives the agents carry on without it. |
| Extra checks from the author's own setup (one that stops a file being overwritten blindly, a checker for instructions to helper agents, and others) | Separate programs | **Not yet.** |

### The step in your own user settings

Auto mode is the mode where Claude decides by itself which commands are safe to run. Claude Code reads the
rules for it only from your own settings file, `~/.claude/settings.json`, never from a project. So the kit
cannot install them for one project. Setup gives you this, to run in a normal terminal:

```
python3 records/tools/add_auto_rules.py            # shows the six lines it would add; writes nothing
python3 records/tools/add_auto_rules.py --apply    # makes a backup first, then adds them
claude auto-mode config                             # check that they are listed
```

It keeps everything already in the file. `--remove --apply` takes the lines out again. The rules then hold in
every project you open, not only this one. If you never use auto mode, skip this step.

### A folder that is safe to wipe

If the file guard blocks a folder you do want Claude to clear, such as a build folder, add it under `env` in
the project's `.claude/settings.json`: `"TEAM_KIT_RM_OK": "repos/app/build"`. Several folders are separated
by `:`. The paths are relative to the project folder.

### Two things the settings file changes that you may notice

- Claude cannot read files outside the project. Add a folder it needs with `/add-dir <folder>`.
- After setup, run `/sandbox` once and check that it shows the sandbox on.
- A command that cannot run inside the sandbox fails instead of running outside it. Run it yourself with
  `! <command>`, or list the tool under `sandbox.excludedCommands`.

One thing to know: the git guard is active in every project where the plugin is turned on. There, Claude can
still switch and create branches. What it cannot do is use git to overwrite a file you have changed: it has to
undo a change by editing the file back. To switch the guard off in one project, disable the plugin there.

The guard reads the commands Claude types, including ones joined together, inside parentheses or `$( )`, or
wrapped in `bash -c`. It does not follow scripts, aliases or `eval`. It asks only for the GitHub commands named
in the README; opening a pull request or an issue runs without a question. It catches the common mistake; the
sandbox is the hard wall.

The file guard reads commands the same way. Claude can still delete single files by name. The guard does not
see a delete done by a script or a program, and it does not stop a file being overwritten.

## All the skills

| Skill | What it is for |
|---|---|
| `/team-kit:setup` | Prepare a project. Run once. |
| `/team-kit:solo-arc` | Do a piece of work, small or large. |
| `/team-kit:manager`, `/team-kit:phase-lead` | Do very large work as two sessions. |
| `/team-kit:audit` | Check code, a plan, or a claim, looking hard for what is wrong. |
| `/team-kit:audit-gate`, `audit-phase`, `audit-intent` | The check steps used by the gate-lead, the phase-lead and the manager. |
| `/team-kit:check-claim` | Check one number or statement before you rely on it. |
| `/team-kit:dispatch-agents` | Decide whether to hand a task to a helper agent, and write clear instructions for it. |
| `/team-kit:checkpoint` | Save everything before Claude's memory is cut short, and pick up afterwards. |
| `/team-kit:save-session` | Finish a session properly: complete the notes and save them. |
| `/team-kit:upkeep` | Go through the list of lessons and turn the good ones into rules. |
| `/team-kit:arc-prep` | Gather the facts about a problem before planning. |
| `gate-plan`, `gate-contract`, `gate-mutation` | Used by the agents themselves: how to write the plan, how to write the contract, and how to prove a test works. |

## Questions

**Why does it ask me so often?** Scope, build and merge are three different decisions. The team never lets one
"yes" cover two of them. On a tiny change this feels slow. On a week of work it stops a wrong guess from being
built.

**Is this the same as writing a spec first?** A spec is one part. The new part is the second agent: it writes
the contract before the code, and it checks the result itself.

**Is this the same as a sandbox?** No. A sandbox limits the damage. It cannot tell you if the result is right.
This kit turns the sandbox on, and then works on getting the result right.

**Is this just agents with job titles?** Titles are the easy part. The work is in the rules between them: who
may change what, how they hand work over, and when one must stop and ask.

**Does it replace `superpowers`?** No. It uses it.

**Can I use it without the large context window?** The team will run, but the size limits in the rules will be
too high. Lower them in `PROTOCOL.md`, section 16, and plan smaller gates.

**The skill files are hard to read. Why?** They are written for the agents, one rule per line. For people, start
with this guide and the [word list](GLOSSARY.md).

**What do I add for my own project?** One small rules file per repository, with its test command. Setup helps
you write it. Everything else is optional.

## What was tested, and what is next

Tested, installed as a plugin on a small test project: the install, setup, the git guard, and one whole gate
from plan to check. The merge at the end was not run in that test. The file guard and the stricter settings
were added after that run. Each guard has its own test on throwaway folders: `bash hooks/selftest.sh` and
`python3 hooks/selftest_file_guard.py`.

Planned next:

- the extra safety checks that are not included yet;
- the test project as a full example you can read;
- a table of what gates cost;
- a skill that checks an existing setup.

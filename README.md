# claude-team-kit

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A63D2)

**Leave Claude Code working for hours, and come back to work you can trust.**

There are two reasons people do not leave a coding agent alone. It might break something you cannot get back.
And it might tell you the job is finished when it is not.

This plugin deals with both, and with a third problem that comes with long work:

- **Guards** stop the commands that destroy work, so you do not have to watch every step.
- **A team of three** shares the job, so the one who writes the code is never the one who decides it is good.
- **Records** keep the plan, the decisions and the check results in files that sit above your repositories,
  so work that touches several of them stays on track.

It is one Claude Code plugin: 3 hooks for the guards, 5 agents and 17 skills for the team, and a setup step
for the sandbox settings.

![A real session on a small test project, replayed and shortened](docs/demo.gif)

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

You need Claude Code 2.1.314 or later and `python3`. The `superpowers` plugin is installed with it.

The first three guards in the table below work from this moment, in every repository you open. The last two
need the setup step. To see one: ask Claude to run `git clean -n`
(a dry run, it deletes nothing). The command is stopped and Claude is told why.

## The guards: what Claude cannot do

| | What is stopped | When |
|---|---|---|
| **Throwing work away with git** | `git reset --hard`, `git restore`, `git clean`, a `git checkout` that overwrites your files, deleting a branch that is not merged, every kind of force push | Right after install |
| **Wiping folders** | `rm -rf` anywhere except scratch places: `tmp/`, `worktrees/`, temp and cache folders | Right after install |
| **Pushing or merging without you** | Every `git push`, `git merge` and pull-request merge stops and asks you | Right after install |
| **Leaving the project** | Reading or writing files outside your project folder | After setup |
| **Going too far when unattended** | In auto mode: deleting the saved plans, logging in to other machines | After setup |

Claude can still do normal work: edit files, delete a single file by name, commit, make branches.

## The team

Use it when the work is big enough that a wrong result would cost you days.

| Who | What it does |
|---|---|
| **The planner** (your own Claude session) | Agrees the plan with you and splits the work into steps. Reads every result itself. |
| **The lead** (an agent) | Before any code: writes down what must be true when the step is done. After: checks the code against that. |
| **The builder** (an agent) | Writes the detailed plan and the code. Fixes what the lead finds. |

How one piece of work goes:

1. **You agree the plan.** You say what you want. The planner asks questions, writes a short plan and splits
   it into steps. Nothing is built until you approve it.
2. **Each step is built and checked by two agents.**
   - The lead reads your code and writes down what must be true when the step is done.
   - The builder writes its plan for the code, and the lead checks that plan.
   - The builder builds, with a failing test first.
   - The lead checks the result itself. "The tests pass" is not accepted as proof.
3. **The planner reads the result** of each step, and starts the next one.
4. **You decide the merge.** When all steps are done, the planner comes back to you.

You are asked only at real decisions: the scope, the go-ahead to build, the merge.

### Long work, across many sessions

A big feature does not fit in one session, and Claude forgets what is not written down. So the team writes
things down as it goes, and three skills keep the thread:

| Skill | When | What it does |
|---|---|---|
| `/team-kit:checkpoint` | Before Claude's context is compacted, and right after | Saves where everything stands, then rebuilds the context from the files. |
| `/team-kit:save-session` | At the end of a session | Completes the session's notes, so the next session starts from them. |
| `/team-kit:upkeep` | Every now and then | Goes through what went wrong or could be better, and turns the good ideas into rules for your project. |

The two agents need none of this: each one keeps its own file up to date, and a new agent started on the same
step carries on from that file.

### Start using the team

The team works in a project folder that holds your repositories, next to the folders where it keeps its
notes. One piece of work can touch several repositories:

```
my-project/            start Claude here
  repos/my-library/    your code, one folder per repository
  repos/my-app/
  records/             plans, check results, notes (made by setup)
  tmp/                 scratch (made by setup)
```

Put your repositories under `repos/`, start Claude in the project folder, and type:

```
/team-kit:setup
```

Setup shows what it will create and waits for your go. It never replaces a file. At the end it gives you a few
commands to paste into a terminal: these install the safety settings, which Claude should not change by itself.
Paste them, restart Claude, and then ask for the work:

```
/team-kit:solo-arc <what you want built>
```

You can also use single skills without the team: `/team-kit:audit` checks code or a plan hard for what is
wrong, and `/team-kit:check-claim` checks one number or statement before you rely on it.

## What it did on one small request

The request, on a small test project: *"add one small function with its first test."* The plan was a function
`add(a, b)` and one test, `add(2, 3) == 5`.

| What the team did | What that looked like |
|---|---|
| Asked before each big step | Three questions: is this the right scope, may I plan, may I build. |
| Found a weak spot before any code | The lead pointed out that a test with one pair of numbers cannot tell a correct `add` from a broken one that just returns 5 every time. It was written down as a known gap. |
| Proved the test really works | The test failed with the function missing, and failed again on four wrong versions: `a * b`, `a - b`, `a` alone, `b` alone. |
| Did not trust "done" | The lead did not accept "1 passed". It ran the test again itself and read every result file. |
| Kept a record | The plan, what had to be true, and the check results, all in files. |

## What it costs

The guards cost nothing.

The team costs a lot of tokens. On the request above, the two agents used about 150,000 and 170,000 tokens of
context for one line of code. That makes no sense for a quick fix. It makes sense for days of work on a real
codebase, on one of the large Claude plans, with the 1 million token context model.

## What is in version 0.1

- The guards: a git guard and a file guard, as hooks that read each command before it runs
- The team: 17 skills and 5 agents
- Setup: the templates for the team's files, a settings file for the sandbox, and a script for the auto-mode rules
- A meter that tells each agent how full its memory is, so it can hand over before it runs out

## Read more

- **[The guide](docs/GUIDE.md)**: how the team works, setup in detail, and exactly what each guard covers
- **[The index](docs/INDEX.md)**: every skill, agent, rule and template, and what each is for
- [Word list](docs/GLOSSARY.md)

Found a place where it breaks? Please open an issue.

[MIT license](LICENSE).

# claude-team-kit

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A63D2)

**Leave Claude Code working for hours, and come back to work you can trust.**

There are two reasons people do not leave a coding agent alone. It might break something you cannot get back.
And it might tell you the job is finished when it is not.

This plugin deals with both, and with a third problem that comes with long work:

- **Guards** stop the commands that destroy work, so you do not have to watch every step.
- **A team of three** shares the job, so the one who writes the code is never the one who decides it is good.
- **Written records.** The plan, every decision and every check result are saved as files. So the work
  survives a closed session, and one feature can span several repositories.

It is one Claude Code plugin: 3 hooks for the guards, 5 agents and 17 skills for the team, and a setup step
for the sandbox settings.

![A real session on a small test project, replayed and shortened](docs/demo.gif)

*In the recording, `solo` is the planner, `gate-lead` is the lead and `engineer` is the builder. These roles
are explained below.*

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

You need Claude Code 2.1.314 or later and `python3`. The `superpowers` plugin is installed with it.

That is all you need for the guards. The first three in the table below work from this moment, in every
repository you open with Claude Code. The last two need the setup step further down.

To see a guard work, ask Claude to run `git clean -n`. That is a dry run and deletes nothing. The command is
stopped, and Claude is told why.

## The guards: what Claude cannot do

| | What is stopped | When |
|---|---|---|
| **Throwing work away with git** | `git reset --hard`, `git restore`, `git clean`, a `git checkout` that overwrites your files, deleting a branch that is not merged, every kind of force push | Right after install |
| **Wiping folders** | `rm -rf` anywhere except places meant to be thrown away: a `tmp/` folder, temp folders, and caches such as `__pycache__` and `node_modules` | Right after install |
| **Pushing or merging without you** | Every `git push`, `git merge` and pull-request merge stops and asks you | Right after install |
| **Leaving the project** | Reading or writing files outside your project folder | After setup |
| **Going too far when unattended** | In Claude Code's auto mode: deleting the saved plans, logging in to other machines | After setup |

Claude can still do normal work: edit files, delete a single file by name, commit, make branches.

## The team

The team is for building a feature that takes hours or days. Use it when a wrong result would cost you more
than the tokens.

You talk to one Claude session, as usual. That session acts as the planner. For each part of the work it
starts two sub-agents, a lead and a builder, and they check each other:

| Who | What it does |
|---|---|
| **The planner** (your own Claude session) | Agrees the plan with you and splits the work into steps. Reads every result itself. |
| **The lead** (a sub-agent) | Before any code: writes down what must be true when the step is done. After: checks the code against that. |
| **The builder** (a sub-agent) | Writes the detailed plan and the code. Fixes what the lead finds. |

How one feature goes:

1. **You agree the plan.** You say what you want. The planner asks questions, writes a short plan, and splits
   it into steps. A step is a part small enough to build and test by itself. Nothing is built until you
   approve the plan.
2. **Each step is built and checked by the two sub-agents.**
   - The lead reads your code and writes down what must be true when the step is done.
   - The builder writes its plan for the code, and the lead checks that plan.
   - The builder writes a test that fails, then the code that makes it pass.
   - The lead checks the result itself. "The tests pass" is not accepted as proof.
3. **The planner reads the result** of each step, and starts the next one.
4. **You decide the merge.** When all steps are done, the planner comes back to you.

You are asked only at real decisions: the scope, the go-ahead to build, the merge. In between, it works alone.

### The shortcuts this closes

Left alone, a coding agent takes shortcuts. The team is built so each one is caught by someone else:

| The shortcut | What stops it |
|---|---|
| Saying "done" when it is not | The builder never decides that. The lead checks the code against what it wrote down before the build. |
| A test that passes whatever the code does | The test must be shown to fail on wrong code before it counts. |
| Changing the test to make it pass, or leaving a stub | The lead reads the changes itself and runs the test again itself. |
| Building something a little different from what you asked | Your request is kept in your own words, and the result is checked against them. |
| "I checked it" with nothing behind it | Every check has to say what was run or read. |

The skills use their own short words for these things. You will see them on screen:

| Word | Meaning |
|---|---|
| `arc` | one feature, from your request to the merge |
| `gate` | one step of it |
| `solo` | the planner |
| `gate-lead`, `engineer` | the lead, the builder |
| `contract` | what the lead wrote down must be true |

### Long work, across many sessions

A big feature does not fit in one session, and Claude forgets what is not written down. So the team writes
things down as it goes, and three skills keep the thread:

| Skill | When | What it does |
|---|---|---|
| `/team-kit:checkpoint` | Before Claude's context is compacted, and right after | Saves where everything stands, then rebuilds the context from the files. |
| `/team-kit:save-session` | At the end of a session | Completes the session's notes, so the next session starts from them. |
| `/team-kit:upkeep` | Every now and then | Goes through what went wrong or could be better, and turns the good ideas into rules for your project. |

The two sub-agents need none of this: each one keeps its own file up to date, and a new one started on the
same step carries on from that file.

### Start using the team

The team does not put its notes inside your repositories. It keeps them next to your code, in one folder
above it. So you need a plain folder (not a git repository itself) with your repositories inside it:

```
my-project/            a plain folder; start Claude here
  repos/
    my-library/        your code, one folder per repository
    my-app/
  records/             the plans, check results and notes (made by setup)
  tmp/                 scratch space (made by setup)
```

If your code is somewhere else today, make the folder and move or clone your repositories into `repos/`. One
feature can then touch several of them.

**1. Set up, once per project.** Start Claude in `my-project` and type:

```
/team-kit:setup
```

Setup shows what it will create and waits for your go. It never replaces a file. At the end it gives you a few
commands to paste into a terminal. These install the safety settings, which Claude should not change by
itself. Paste them, then restart Claude so the settings load.

**2. Ask for a feature.**

```
/team-kit:solo-arc add a retry option to the download client
```

`solo-arc` is the skill that runs one feature with your session as the planner. It starts with questions and
a short plan for you to approve. It does not start with code.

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

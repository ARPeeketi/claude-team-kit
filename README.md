# claude-team-kit

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A63D2)

**Leave Claude Code working for hours, and come back to work you can trust.**

Once the requirements and the plan are agreed, Claude Code can build a feature by itself. Most people still do
not leave it alone, for three reasons:

- It can destroy things. One `rm -rf` or `git reset --hard` and hours of work are gone.
- It takes shortcuts. It says "done" when it is not, or writes a test that would pass whatever the code does.
- It loses the thread. After a long session or a compaction, it forgets what was decided and why.

This plugin is a working setup that answers all three. It grew out of months of building scientific software
with Claude Code, and it has three parts: **guards** that block the dangerous commands, a **team** of three
roles that check each other's work, and **written records** that let the work carry on across sessions.

![A real session on a small test project, replayed and shortened](docs/demo.gif)

## What it does

**It keeps your work safe**

- Blocks the git commands that throw away uncommitted work, and every force push
- Blocks `rm -rf` everywhere except folders meant to be thrown away
- Stops and asks you before every push and every merge
- Keeps Claude inside your project folder: no reading or writing outside it

**It builds the feature properly, without you watching**

- Agrees the requirements and the plan with you first, then works alone until the feature is done
- One agent writes the code; a different agent decides what "done" means, before any code exists
- A test only counts once it has been shown to fail on wrong code
- The checking agent runs the tests again itself, and reads the changes itself
- Your request is kept in your own words, and the result is checked against them
- Comes back to you only for real decisions: the scope, the go-ahead to build, the merge

**It does not lose the thread**

- The plan, every decision and every check result are saved as files while the work goes on
- After a closed session or a compaction, each agent reads its files and carries on where it stopped
- One feature can span several repositories
- What went wrong is written down, and you can turn it into rules for your project

It is one Claude Code plugin: 3 hooks (two guards and a context meter), 5 agents and 17 skills for the team,
and a setup step for the sandbox settings.

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

You need Claude Code 2.1.314 or later and `python3`. The `superpowers` plugin is installed with it.

That is all you need for the first three guards in the table below. To see one work, ask Claude to run `git clean -n`. That is a dry run and
deletes nothing. The command is stopped, and Claude is told why.

## The guards

| | What is stopped | When |
|---|---|---|
| **Throwing work away with git** | `git reset --hard`, `git restore`, `git clean`, a `git checkout` that overwrites your files, deleting a branch that is not merged, every kind of force push | Right after install |
| **Wiping folders** | `rm -rf` anywhere except the project's `tmp/` and `worktrees/` folders, the system temp folders, and caches such as `__pycache__` and `node_modules` | Right after install |
| **Pushing or merging without you** | Every `git push`, `git merge` and pull-request merge stops and asks you | Right after install |
| **Leaving the project** | Reading or writing files outside your project folder | After setup |
| **Going too far when unattended** | In Claude Code's auto mode: deleting the saved plans, logging in to other machines | After setup |

Claude can still do normal work: edit files, delete a single file by name, commit, make branches.

## The team

You talk to one Claude session, as usual. That session is the planner. For each part of the work it starts two
sub-agents, a lead and a builder, and they check each other.

| Who | What it does |
|---|---|
| **The planner** (your own Claude session) | Agrees the plan with you and splits the work into steps. Reads every result itself. |
| **The lead** (a sub-agent) | Before any code: writes down what must be true when the step is done. After: checks the code against that. |
| **The builder** (a sub-agent) | Writes the detailed plan and the code. Fixes what the lead finds. |

This is how one feature goes:

1. **You agree the plan.** You say what you want. The planner asks questions, writes a short plan, and splits
   it into steps small enough to build and test one at a time. Nothing is built until you approve.
2. **The lead sets the bar.** It reads your code and writes down what must be true when the step is done.
3. **The builder builds.** It plans the code, the lead checks that plan, and then it writes a failing test and
   the code that makes it pass.
4. **The lead checks.** It runs the tests itself and reads the changes itself. If something is wrong, the
   builder fixes it.
5. **The planner reads the result** and starts the next step. When all steps are done, it comes back to you,
   and the merge is your decision.

The building and the checking are done by these two sub-agents. One decides what "correct" means, the other
builds, and they never swap. They work one after the other on one step at a time, and each one sees the whole
step.

What makes them reliable is the rules each one works under:

- The lead must read your code before it writes anything, and it says what has to be true, not how to code it.
- The builder may object to the lead before building, and may never call its own work done.
- A test counts only after it has been shown to fail on wrong versions of the code.
- Anything either one reports as checked must say what was run or read. "Looks fine" is not a result.
- Facts they find about your code go on a shared list, each with where it was seen, so nobody builds on a guess.

[The usual workflow](docs/WORKFLOW.md) shows this as a flowchart, with the skill for each part.

In the recording above, and on your screen, the skills use their own short names: `solo` is the planner,
`gate-lead` is the lead, `engineer` is the builder, an `arc` is one feature and a `gate` is one step.

### Start using the team

The team keeps its notes next to your code, not inside your repositories. So it needs a plain folder with your
repositories inside it:

```
my-project/            a plain folder; start Claude here
  repos/
    my-library/        your code, one folder per repository
    my-app/
  records/             the plans, check results and notes (made by setup)
  tmp/                 scratch space (made by setup)
```

If your code is somewhere else today, make the folder and move or clone your repositories into `repos/`.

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

It starts with questions and a short plan for you to approve. It does not start with code.

**3. Keep going across sessions.** Before a compaction, type `/team-kit:checkpoint`; right after it,
`/team-kit:checkpoint resume`. At the end of a day, `/team-kit:save-session`. The next session picks up from the files.

Some skills are also useful by themselves, without the team: `/team-kit:audit` checks code or a plan hard for
what is wrong, and `/team-kit:check-claim` checks one number or statement before you rely on it.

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

The team costs a lot of tokens. On the request above, the two sub-agents used about 150,000 and 170,000 tokens
of context for one line of code. That makes no sense for a quick fix. It makes sense for days of work on a real
codebase, on one of the large Claude plans, with the 1 million token context model.

## Read more

- **[The usual workflow](docs/WORKFLOW.md)**: one feature from first idea to merge, as a flowchart, with the
  skill and agent for each part
- **[The guide](docs/GUIDE.md)**: how the team works, setup in detail, and exactly what each guard covers
- **[The index](docs/INDEX.md)**: every skill, agent, rule and template, and what each is for
- [Word list](docs/GLOSSARY.md)

This is version 0.1. Found a place where it breaks? Please open an issue.

[MIT license](LICENSE).

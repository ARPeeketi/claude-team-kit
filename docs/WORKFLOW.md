# The usual workflow

This page shows how one feature normally goes with claude-team-kit, from the first idea to the merge, and
which skill or agent does each part. The [README](../README.md) says what the kit is; the
[guide](GUIDE.md) explains the roles and setup in more detail.

A few words first: an **arc** is one feature. A **gate** is one step of it. **Solo** is your own Claude
session acting as the planner. The **gate-lead** and the **engineer** are the two sub-agents it starts.

## The picture

```mermaid
flowchart TD
    A["You have an idea or a problem"] --> B["/team-kit:arc-prep (optional)<br/>gather the facts: what exists, what a change would touch"]
    B --> C["/team-kit:solo-arc &lt;what you want&gt;"]
    A --> C
    C --> D["Solo asks questions and writes the spec<br/>(your requirements, in your words)"]
    D --> E{"You: is this the right scope?"}
    E -- no --> D
    E -- yes --> F["Solo splits the work into gates<br/>and writes the plan"]
    F --> G{"You: may it build?"}
    G -- no --> F
    G -- yes --> H["Solo starts two sub-agents for the gate:<br/>gate-lead and engineer"]

    subgraph GATE["One gate (repeats for every gate)"]
        H --> I["gate-lead reads the code and writes the contract:<br/>what must be true when the gate is done"]
        I --> J["engineer reads it, may object,<br/>then writes its plan for the code"]
        J --> K{"gate-lead: is the plan good?"}
        K -- no --> J
        K -- yes --> L["engineer builds:<br/>a failing test, then the code"]
        L --> M["gate-lead checks the result itself:<br/>runs the tests, reads the changes"]
        M -- problems --> L
        M -- pass --> N["Solo reads the changes itself<br/>and closes the gate"]
    end

    N --> O{"More gates?"}
    O -- yes --> H
    O -- no --> P["Final check of the whole feature<br/>against your requirements"]
    P --> Q{"You: merge?"}
    Q -- yes --> R["Merged. Lessons go on the list."]
```

## The same thing in words

### 1. Before you start (optional): `/team-kit:arc-prep`

Use this when the problem is not clear yet. It reads the code and writes down the facts: what exists today,
what each part is for, what a change would have to touch, and which questions only you can answer. It changes
no code and decides nothing.

Skip it for work you already understand.

### 2. Start the feature: `/team-kit:solo-arc <what you want>`

Your session becomes the planner ("solo"). It does three things before any code is written:

1. **Asks you questions** until the requirements are clear, and writes them into a short document called the
   spec. Your own words are kept as you said them.
2. **Waits for your yes** on the scope.
3. **Splits the work into gates** and writes the plan. Each gate is small enough to build and test by itself.
   It waits for your yes again before building.

For a very small change it says so and proposes a lighter route.

### 3. Each gate: two sub-agents build and check

Solo writes a short brief for the gate and starts two sub-agents. From here it works without you.

| Step | Who | What happens |
|---|---|---|
| Contract | gate-lead | Reads the code. Writes down what must be true when the gate is done, and how that will be shown. |
| Objection | engineer | Reads the contract. If something in it is wrong or cannot be built, it says so now. |
| Code plan | engineer | Writes the detailed plan: which files, which tests, in which order. |
| Plan review | gate-lead | Checks the plan against the contract. No code is written until it agrees. |
| Build | engineer | Writes a test that fails, then the code that makes it pass. Shows the test also fails on wrong versions of the code. |
| Audit | gate-lead | Runs the tests itself and reads the changes itself. Sends problems back to the engineer. |
| Close | solo | Reads the changes itself, notes what was learned, and starts the next gate. |

The two sub-agents talk to each other with short signals ("your turn"). The work itself is passed through
files, so nothing depends on a message arriving. While they work, solo wakes up at set times to check on them.

Each sub-agent may start small helpers for simple jobs: a `locator` to find things in the code, an
`implementer` to make one exact edit, a `reviewer` to compare an edit with what was asked.

### 4. The end of the feature

When the last gate is closed, the whole feature is checked once more against your requirements, by a fresh
gate-lead that did not build any of it. Solo then shows you what was asked and what was delivered, point by
point.

**The merge is yours.** Nothing is pushed or merged without your yes.

### 5. While all this runs: keeping the thread

A feature usually takes longer than one session. Three skills keep it going:

| When | Skill | What it does |
|---|---|---|
| Claude's context is getting full (about 80%) | `/team-kit:checkpoint` | Saves where everything stands. After the compaction, type `/team-kit:checkpoint resume` and it rebuilds the context from the files. |
| You stop for the day | `/team-kit:save-session` | Completes the session's notes. The next session reads them and carries on. |
| Every few features | `/team-kit:upkeep` | Goes through the list of things that went wrong or could be better, with you, and turns the good ones into rules. |

The sub-agents do not need these. Each one writes its own file as it goes. If one stops, solo starts a new one
on the same gate and it carries on from that file. A meter tells each sub-agent how full its context is, so it
can hand over before it runs out.

## Where things are saved

| What | Where |
|---|---|
| The spec (your requirements, and the list of gates for a small feature) | `records/specs/` |
| The plan of a large feature with several phases | `records/plans/` |
| For each gate: the brief, the contract, the code plan and the check results | `records/audits/<arc>/` |
| Output of test runs | `evidence/<arc>/` |
| Each role's own notes | `records/planning/sessions/` |
| Lessons waiting to become rules | `records/planning/SKILL_UPGRADE_QUEUE.md` |
| Things to do later | `records/TODO.md` |

## Other ways to use it

- **Very large work** (several phases, design decisions in more than one repository): two sessions share the
  planner's job. One runs `/team-kit:manager` and talks to you; the other runs `/team-kit:phase-lead` and runs
  the gates.
- **Just a check:** `/team-kit:audit` looks hard for what is wrong in code, a plan or a document.
  `/team-kit:check-claim` checks one number or statement before you rely on it.
- **Handing a job to a helper agent:** `/team-kit:dispatch-agents` helps decide whether to, and writes clear
  instructions for it.

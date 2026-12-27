# records/tools — the project's own small tools

Before writing a new script, look here: one may already do the job. When you add a tool, add its line.

| Tool | What it does | How to run it |
|---|---|---|
| `run_tests.py` | Runs a pytest command in a given checkout and saves everything it prints to a log, with the commit and state of each repository at the start and the end. | `<project>/.venv/bin/python records/tools/run_tests.py <checkout> <log> -- <pytest args>` |
| `phase_a_sweep.py` | Checks a seat file or session file for the usual slips before a compaction: one status block, the index complete, every named file present. Changes nothing. | `python3 records/tools/phase_a_sweep.py <the file> --root <project>` |

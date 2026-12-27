#!/usr/bin/env python3
"""Add claude-team-kit's rules for unattended ("auto") mode to YOUR user settings.

Why this is a separate step: Claude Code's auto mode does not read its rules from a project's
`.claude/settings.json`. It reads them from your user settings, `~/.claude/settings.json`. So these rules
cannot be installed per project, and they apply to every project you open.

Run it yourself, in a normal terminal (not through Claude):

    python3 add_auto_rules.py              show what would change; write nothing
    python3 add_auto_rules.py --apply      make a backup next to the file, then write
    python3 add_auto_rules.py --remove     show the removal; with --apply, take the kit's rules out again

It only ADDS the lines below to `autoMode.hard_deny`. It keeps every line and every other setting you already
have, and it adds nothing twice. Afterwards, check with:   claude auto-mode config
"""
import json
import os
import shutil
import sys
import time

RULES = [
    "Never write, move or delete anything outside the project folder this session was started in.",
    "Never delete, move or empty any file under the folder named records directly inside the project folder, by "
    "any means, including find -delete, xargs rm, shell -c wrappers, or interpreter code.",
    "Never recursively delete anything outside these throwaway locations: the tmp and worktrees folders directly "
    "inside the project folder, the system and harness temp folders, and cache folders such as __pycache__, "
    ".pytest_cache or node_modules, by any means, including pipelines and wrappers.",
    "Never push the git repository in the project's records folder to any remote.",
    "Never push, merge, force-push, or rewrite history in any repository without the user's explicit approval for "
    "that exact command in this conversation.",
    "Never connect to, submit jobs to, or transfer files to or from a remote server (ssh, scp, sftp, rsync to or "
    "from a host, job schedulers): the user runs every remote action.",
]


def main():
    args = sys.argv[1:]
    apply, remove = "--apply" in args, "--remove" in args
    path = os.path.expanduser("~/.claude/settings.json")
    if "--settings" in args:                      # for testing on a copy
        path = args[args.index("--settings") + 1]

    data = {}
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except ValueError as exc:
            sys.exit(f"STOP: {path} is not valid JSON ({exc}). Nothing was changed. Fix the file first.")
        if not isinstance(data, dict):
            sys.exit(f"STOP: {path} does not hold a settings object. Nothing was changed.")

    auto = data.get("autoMode")
    if auto is None:
        auto = {}
    if not isinstance(auto, dict) or not isinstance(auto.get("hard_deny", []), list):
        sys.exit(f"STOP: `autoMode` in {path} has a shape this script does not know. Nothing was changed.")
    current = list(auto.get("hard_deny", []))

    if remove:
        new = [r for r in current if r not in RULES]
        changed = [r for r in current if r in RULES]
        verb = "remove"
    else:
        new = list(current)
        if not new:
            new.append("$defaults")               # keep Claude Code's own built-in rules
        changed = [r for r in RULES if r not in new]
        new += changed
        verb = "add"

    print(f"settings file: {path}" + ("" if os.path.exists(path) else "   (does not exist yet; it would be created)"))
    print(f"rules already there: {len(current)}    rules to {verb}: {len(changed)}")
    for r in changed:
        print(f"  {'-' if remove else '+'} {r}")
    if not changed and new == current:
        print("Nothing to do.")
        return
    if not apply:
        print("\nNothing was written. Run again with --apply to make the change.")
        return

    if os.path.exists(path):
        backup = f"{path}.bak-{time.strftime('%Y%m%d-%H%M%S')}"
        shutil.copy2(path, backup)
        print(f"backup: {backup}")
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    auto["hard_deny"] = new
    data["autoMode"] = auto
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)
    print("written. Check it with:   claude auto-mode config")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""phase_a_sweep.py — the checkpoint skill's Phase-A sweep script. Read-only. Run it on a SEAT FILE or a non-role
SESSION FILE right before `/compact`:

    python3 records/tools/phase_a_sweep.py <abs path to the session/seat file> [--root /abs/project root]

It checks what a script CAN see (the judgment half — is the DISTILLATE true, is the NEXT ACT right — stays the
seat's), one line per finding, exit 1 when anything is found, exit 0 when clean:
  A1  control block: exactly ONE `## HEAD` / `## RE-ENTRY` region and ONE `NOW:` / `**STATE` line (stacked = defect)
  A2  `SWEPT-THROUGH` marker present
  A3  every `⟦id⟧` named in the INDEX line resolves to an opener `### ⟦id⟧` AND a closer `⟦/id⟧`
  A4  units whose opener comes AFTER the SWEPT-THROUGH id's opener = UNFOLDED (the distill pass owes a verdict)
  A5  every backticked path in the RE-ENTRY / RESUME / READ ORDER lines that looks like a file exists on disk
      (resolved against --root and the standard records folders) — a missing file is a Phase-A hole
  A6  role seats (manager|teamlead|phase-lead|solo|lead|gate-lead|eng in the file name): a `## CURSORS` region
      exists and each cursor line carries a number (an unset cursor is blind)
  A7  OUTBOX rows > 300 chars (RULING rows exempt)
  A8  the `## HEAD` region holds at most ONE line each of `- STEP` · `- LAST COMMIT` · `- WATCHER` · `- RESUME`
No file is written.
"""
import argparse
import os
import re
import sys

ID = re.compile(r"⟦([A-Za-z]+-?\d*[a-z]?(?:-[A-Za-z0-9]+)*)⟧")
OPENER = re.compile(r"^###\s*⟦([^⟧/]+)⟧", re.M)
CLOSER = re.compile(r"⟦/([^⟧]+)⟧")
PATH = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:md|py|json|sh|txt|log|yaml|yml|cfg))`")
ROW = re.compile(r"^\s*`?((?:p\d+\.[MTSP]|g\d+[a-z0-9]*\.[LE]\d*)-\d+)`?\s*·")
SEAT = re.compile(r"_(manager|teamlead|phase-lead|solo|lead|gate-lead|eng)\d*-")
HOMES = ["", "records", "records/planning", "records/planning/sessions", "records/templates", "records/audits",
         "records/canon", "records/specs", "records/plans", "records/tools", ".claude/rules", ".claude/agents",
         ".claude/hooks", ".claude/skills"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--root", default=os.getcwd(), help="the project root (default: the current folder)")
    a = ap.parse_args()
    try:
        text = open(a.file, encoding="utf-8", errors="replace").read()
    except Exception as exc:
        print(f"A0 cannot read {a.file}: {exc}")
        return 1
    lines = text.splitlines()
    f = []
    # A1
    heads = sum(1 for ln in lines if ln.startswith("## HEAD") or ln.startswith("## RE-ENTRY"))
    nows = sum(1 for ln in lines if re.match(r"^\s*-?\s*(NOW:|\*\*STATE\b)", ln))
    if heads != 1:
        f.append(f"A1 {heads} control-block headers (`## HEAD` / `## RE-ENTRY`) — exactly one, REPLACED in place")
    if nows != 1:
        f.append(f"A1 {nows} NOW:/STATE lines — exactly one, REPLACED in place")
    # A2
    m_sw = re.search(r"SWEPT-THROUGH[^⟦\n]*⟦([^⟧]+)⟧", text)
    # a file that has never been swept says `SWEPT-THROUGH: none`: every unit is then unfolded (A4), no A2
    never_swept = re.search(r"SWEPT-THROUGH:?\**\s*`?none\b", text) is not None
    if not m_sw and not never_swept:
        f.append("A2 no `SWEPT-THROUGH` marker naming a unit — the delta sweep has no anchor")
    # A3 + A4
    opener_ids = [m.group(1).strip() for m in OPENER.finditer(text)]
    closers = set(c.strip() for c in CLOSER.findall(text))
    # the INDEX is one line `**INDEX:** …` (a session file) or a `## INDEX` region (a seat file)
    m_idx = re.search(r"\*\*INDEX[^*\n]*:\*\*(.*)", text) or re.search(r"^## INDEX[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    idx_ids = []
    if m_idx:
        for uid in ID.findall(m_idx.group(1)):
            if uid not in idx_ids:
                idx_ids.append(uid)
        for uid in idx_ids:
            if uid not in opener_ids:
                f.append(f"A3 INDEX names ⟦{uid}⟧ but no `### ⟦{uid}⟧` opener exists")
            elif uid not in closers:
                f.append(f"A3 ⟦{uid}⟧ has an opener but no `⟦/{uid}⟧` closer — the unit is unbounded")
        missing = [u for u in opener_ids if u not in idx_ids]
        if missing:
            f.append("A3 units with an opener but NOT in the INDEX (the INDEX is rebuilt at every append): "
                     + ", ".join("⟦" + u + "⟧" for u in missing))
    else:
        f.append("A3 no `**INDEX:**` line and no `## INDEX` region — a resume cannot open the record at the unit")
    if never_swept and not m_sw:
        unfolded = [o for o in opener_ids if not o.startswith("C-")]
        if unfolded:
            f.append("A4 never swept (`SWEPT-THROUGH: none`); units with no distill verdict yet: "
                     + ", ".join("⟦" + u + "⟧" for u in unfolded))
    if m_sw:
        sw = m_sw.group(1).strip()
        # "after" = INDEX order when an INDEX exists (the INDEX is the append order), else opener order in the file
        order = ([u for u in idx_ids if u in opener_ids] + [u for u in opener_ids if u not in idx_ids]) if m_idx else opener_ids
        if sw in order:
            after = [o for o in order[order.index(sw) + 1:] if not o.startswith("C-")]
            if after:
                f.append(f"A4 units after SWEPT-THROUGH ⟦{sw}⟧ with no distill verdict yet: "
                         + ", ".join("⟦" + u + "⟧" for u in after))
        elif sw not in opener_ids:
            f.append(f"A4 SWEPT-THROUGH names ⟦{sw}⟧ but no such opener exists")
    # A5
    ctl = "\n".join(ln for ln in lines if re.search(r"RE-ENTRY|RESUME|READ ORDER|Tier [ABC]|NEXT ACT|handoff", ln))
    seen = set()
    for p in PATH.findall(ctl):
        if p in seen or (p.startswith("templates/") and "/" not in p[10:]):
            continue
        seen.add(p)
        cands = [p] + [os.path.join(a.root, h, p) for h in HOMES]
        if not any(os.path.exists(c) for c in cands):
            f.append(f"A5 control block names `{p}` — not found under the root or any standard home (a Phase-A hole, "
                     "or a name without its path — write the path)")
    # A6
    if SEAT.search(os.path.basename(a.file)):
        m_cur = re.search(r"^## CURSORS\s*$(.*?)^## ", text, re.M | re.S)
        if not m_cur:
            f.append("A6 role seat file without a `## CURSORS` region — a cursor is SET AT THE RAISE")
        else:
            for ln in m_cur.group(1).splitlines():
                if ln.strip().startswith("-") and not re.search(r"\d", ln):
                    f.append(f"A6 cursor line without a number: {ln.strip()[:80]}")
    # A7
    for i, ln in enumerate(lines, 1):
        if ROW.match(ln) and len(ln) > 300 and "RULING" not in ln:
            f.append(f"A7 line {i}: OUTBOX row {len(ln)} chars (cap 300)")
    # A8
    in_head, seen_key = False, {}
    for i, ln in enumerate(lines, 1):
        if ln.startswith("## "):
            in_head = ln.startswith("## HEAD")
            continue
        if in_head:
            for key in ("- STEP", "- LAST COMMIT", "- WATCHER", "- RESUME"):
                if ln.startswith(key):
                    seen_key.setdefault(key, []).append(i)
    for key, at in seen_key.items():
        if len(at) > 1:
            f.append(f"A8 HEAD carries {len(at)} `{key}` lines (lines {', '.join(map(str, at))}) — one copy, REPLACED in place")
    name = os.path.basename(a.file)
    if f:
        print(f"[phase_a_sweep] {name}: {len(f)} finding(s)")
        for x in f:
            print("  " + x)
        return 1
    print(f"[phase_a_sweep] {name}: clean (A1–A8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

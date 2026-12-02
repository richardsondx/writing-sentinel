#!/usr/bin/env python3
"""Append new rules from a feedback file, with dedupe, and update the ledger.

Feedback file format: one block per point, fields as in kit/templates/feedback.md.
A point is a duplicate when a rule with the same medium and the same
normalised rule text already exists. Duplicates are reported, not appended.
Ids are append only: the next id is one above the highest id in the file.

Usage:
  python3 kit/update.py --feedback feedback.md --rules EXPECTATIONS.md --ledger rule-ledger.csv --date 2026-01-15
"""
import argparse, csv, re, sys
from pathlib import Path

def norm(s): return re.sub(r"\s+", " ", s.strip().lower())

def parse_feedback(path):
    blocks, cur = [], None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("### point"):
            cur = {}; blocks.append(cur); continue
        if cur is not None and ":" in s and not s.startswith("**"):
            k, v = s.split(":", 1); cur[k.strip().lower()] = v.strip()
        elif cur is not None and s.startswith("**") and ":**" in s:
            k, v = s.split(":**", 1); cur[k.strip("* ").lower()] = v.strip()
    return [b for b in blocks if b]

def parse_existing(path):
    text = Path(path).read_text(encoding="utf-8")
    ids = [int(x) for x in re.findall(r"^##\s+S(\d+):", text, re.MULTILINE)]
    rules = set()
    for m in re.finditer(r"^##\s+(S\d+):\s*(.*)$\n\*\*Medium:\*\*\s*(\S+)", text, re.MULTILINE):
        rules.add((m.group(3).strip().lower(), norm(m.group(2))))
    return text, (max(ids) if ids else 0), rules

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feedback", required=True); ap.add_argument("--rules", required=True)
    ap.add_argument("--ledger", required=True); ap.add_argument("--date", required=True)
    a = ap.parse_args()
    points = parse_feedback(a.feedback)
    text, top, existing = parse_existing(a.rules)
    added, dupes = [], []
    out = text.rstrip() + "\n"
    new_rows = []
    for b in points:
        title = b.get("rule", ""); medium = b.get("medium", "global").lower()
        if not title: continue
        key = (medium, norm(title))
        if key in existing:
            dupes.append(title); continue
        existing.add(key); top += 1; rid = f"S{top:03d}"
        patterns = b.get("patterns", "manual")
        pat_line = "manual" if patterns.lower() == "manual" else " | ".join(f"`{p.strip().strip('`')}`" for p in patterns.split("|"))
        out += (f"\n## {rid}: {title}\n**Medium:** {medium}\n**Your words:** \"{b.get('quote','')}\"\n"
                f"**Source:** {b.get('source','feedback')}\n**Before:** {b.get('before','')}\n**After:** {b.get('after','')}\n"
                f"**Patterns:** {pat_line}\n**Check:** {b.get('check','none')}\n")
        added.append(rid); new_rows.append({"rule_id": rid, "title": title, "medium": medium, "status": "Active", "added_date": a.date})
    Path(a.rules).write_text(out, encoding="utf-8")
    exists = Path(a.ledger).exists()
    with open(a.ledger, "a", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=["rule_id","title","medium","status","added_date"])
        if not exists: wr.writeheader()
        wr.writerows(new_rows)
    print(f"points read: {len(points)}")
    print(f"rules added: {len(added)} ({', '.join(added) if added else 'none'})")
    print(f"duplicates skipped: {len(dupes)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

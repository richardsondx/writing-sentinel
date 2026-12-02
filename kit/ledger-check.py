#!/usr/bin/env python3
"""Check the rule ledger matches the expectations file.

Usage: python3 kit/ledger-check.py --rules EXPECTATIONS.md --ledger rule-ledger.csv
Exit 0 when they match, 1 when they do not.
Ledger columns: rule_id,title,medium,status,added_date
"""
import argparse, csv, re, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", required=True); ap.add_argument("--ledger", required=True)
    a = ap.parse_args()
    text = open(a.rules, encoding="utf-8").read()
    live = re.findall(r"^##\s+(S\d+):", text, re.MULTILINE)
    rows = list(csv.DictReader(open(a.ledger, newline="", encoding="utf-8")))
    ids = [r["rule_id"].strip() for r in rows]
    errors = []
    if len(ids) != len(set(ids)): errors.append("ledger has duplicate rule ids")
    if len(live) != len(set(live)): errors.append("rules file has duplicate rule ids")
    if set(live) != set(ids):
        errors.append(f"rules missing from ledger: {sorted(set(live)-set(ids))}")
        errors.append(f"ledger rows with no rule: {sorted(set(ids)-set(live))}")
    for r in rows:
        if not r["added_date"].strip(): errors.append(f"{r['rule_id']} has no added date")
        if r["status"].strip() not in ("Active", "Retired"): errors.append(f"{r['rule_id']} has unknown status {r['status']!r}")
    active = sum(1 for r in rows if r["status"].strip() == "Active")
    print(f"live rules: {len(live)} ledger rows: {len(rows)} active: {active}")
    if errors:
        print("FAIL"); [print(f"- {e}") for e in errors]; return 1
    print("OK: ledger matches the rules file"); return 0

if __name__ == "__main__":
    sys.exit(main())

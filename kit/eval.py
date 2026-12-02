#!/usr/bin/env python3
"""Regression eval for the Writing Sentinel checker.

Reads kit/eval/manifest.csv (file,medium,expected) and runs check.py logic
on each fixture against a rules file. Bar: at least 8 of 10 bad drafts
flagged, 0 of 10 good drafts flagged.

Usage: python3 kit/eval.py --rules examples/alex-expectations.md --eval-dir kit/eval
"""
import argparse, csv, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", required=True); ap.add_argument("--eval-dir", required=True)
    a = ap.parse_args()
    here = Path(__file__).resolve().parent
    check = here / "check.py"
    rows = list(csv.DictReader(open(Path(a.eval_dir)/"manifest.csv", newline="", encoding="utf-8")))
    bad_total = bad_caught = good_total = good_flagged = 0
    for r in rows:
        p = subprocess.run([sys.executable, str(check), "--draft", str(Path(a.eval_dir)/r["file"]),
                            "--medium", r["medium"], "--rules", a.rules], capture_output=True, text=True)
        flagged = p.returncode == 1
        if r["expected"] == "bad":
            bad_total += 1; bad_caught += 1 if flagged else 0
            if not flagged: print(f"MISS: {r['file']} ({r['medium']}) should be flagged")
        else:
            good_total += 1; good_flagged += 1 if flagged else 0
            if flagged: print(f"FALSE FLAG: {r['file']} ({r['medium']})\n{p.stdout}")
    print(f"bad drafts caught: {bad_caught}/{bad_total} (bar: at least 8 of 10)")
    print(f"good drafts flagged: {good_flagged}/{good_total} (bar: 0)")
    ok = bad_caught >= 8 and good_flagged == 0
    print("eval result: PASS" if ok else "eval result: FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

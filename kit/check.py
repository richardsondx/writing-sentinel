#!/usr/bin/env python3
"""Writing Sentinel pattern checker (medium aware).

Reads rules from an expectations file, keeps the Global rules plus the
rules for one medium, and scans a draft line by line.

Rule format (see kit/templates/rule.md):
  ## S001: Title
  **Medium:** global | tweet | social-post | article | newsletter | joke | speech | video-script | email
  **Patterns:** `regex` | `regex`        (or the word: manual)
  **Check:** none | length:200 | sentence_words:25

Usage:
  python3 kit/check.py --draft DRAFT --medium tweet --rules EXPECTATIONS.md

Exit code: 0 when no violation is found, 1 when at least one violation
is found, 2 on a usage or file error. A clean pattern run does not clear
manual rules; a person or the agent must still read those.
"""
import argparse, re, sys

def parse_rules(path):
    rules, current = [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            h = re.match(r"##\s+(S\d+):\s*(.*)", s)
            if h:
                current = {"id": h.group(1), "name": h.group(2).strip(),
                           "medium": "global", "patterns": [], "check": "none"}
                rules.append(current); continue
            if s.startswith("## "):
                current = None; continue
            if current is None: continue
            if s.startswith("**Medium:**"):
                current["medium"] = s[len("**Medium:**"):].strip().lower()
            elif s.startswith("**Patterns:**"):
                body = s[len("**Patterns:**"):].strip()
                if body.lower() != "manual":
                    parts = [p.strip().strip("`") for p in body.split("|")]
                    current["patterns"] = [p for p in parts if p]
            elif s.startswith("**Check:**"):
                current["check"] = s[len("**Check:**"):].strip().lower()
    return rules

def main():
    ap = argparse.ArgumentParser(description="Check a draft against Writing Sentinel rules for one medium.")
    ap.add_argument("--draft", required=True)
    ap.add_argument("--medium", required=True)
    ap.add_argument("--rules", required=True)
    args = ap.parse_args()
    medium = args.medium.strip().lower()
    try:
        rules = parse_rules(args.rules)
    except OSError as e:
        print(f"cannot read rules file: {e}", file=sys.stderr); return 2
    if not rules:
        print("no rules found", file=sys.stderr); return 2
    active = [r for r in rules if r["medium"] in ("global", medium)]
    compiled = []
    for r in active:
        for p in r["patterns"]:
            try: compiled.append((r, re.compile(p, re.IGNORECASE)))
            except re.error as e:
                print(f"bad pattern in {r['id']}: {p} ({e})", file=sys.stderr); return 2
    violations = 0
    try:
        lines = open(args.draft, encoding="utf-8").read().splitlines()
    except OSError as e:
        print(f"cannot read draft: {e}", file=sys.stderr); return 2
    for lineno, text in enumerate(lines, 1):
        for r, rx in compiled:
            m = rx.search(text)
            if m:
                violations += 1
                print(f"line {lineno}: {r['id']} ({r['name']}, {r['medium']}) matched {m.group(0)!r} in: {text.strip()}")
        for r in active:
            if r["check"].startswith("length:"):
                limit = int(r["check"].split(":",1)[1])
                if len(text) > limit:
                    violations += 1
                    print(f"line {lineno}: {r['id']} ({r['name']}, {r['medium']}) line has {len(text)} characters, limit is {limit}")
            elif r["check"].startswith("sentence_words:"):
                limit = int(r["check"].split(":",1)[1])
                for sent in re.split(r"[.!?]+", text):
                    words = len(sent.split())
                    if words > limit:
                        violations += 1
                        print(f"line {lineno}: {r['id']} ({r['name']}, {r['medium']}) sentence has {words} words, limit is {limit}")
    manual = [r for r in active if not r["patterns"] and r["check"] == "none"]
    print("---")
    print(f"medium: {medium}")
    print(f"rules loaded: {len(rules)} (active for this medium: {len(active)})")
    print(f"pattern violations: {violations}")
    print("manual rules needing a read: " + (", ".join(r["id"] for r in manual) if manual else "none"))
    print("result: PASS, 0 pattern violations" if violations == 0 else f"result: FAIL, {violations} pattern violation(s)")
    return 0 if violations == 0 else 1

if __name__ == "__main__":
    sys.exit(main())

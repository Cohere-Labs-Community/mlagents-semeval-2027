"""Export sign-up (or warm-up) issues to a CSV you can open in Excel or Google Sheets.

Usage:
    python admin/export_signups.py                       # -> signups.csv
    python admin/export_signups.py --label warmup -o warmups.csv

Needs the GitHub CLI (`gh`), logged in. Reads the issue-form answers from each
issue body ("### Question" followed by the answer).
"""
import argparse
import csv
import json
import re
import subprocess

REPO = "dpaul0501/cohere-labs-semeval-2027"


def parse_form(body):
    """Issue forms render as '### <label>\\n\\n<answer>' blocks."""
    fields = {}
    for block in re.split(r"^### ", body or "", flags=re.M)[1:]:
        label, _, answer = block.partition("\n")
        answer = answer.strip()
        if answer == "_No response_":
            answer = ""
        # Checkbox answers: keep only ticked boxes.
        if answer.startswith("- ["):
            answer = "; ".join(l[6:].strip() for l in answer.splitlines() if l.startswith("- [X]"))
        fields[label.strip()] = answer
    return fields


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="signup")
    ap.add_argument("-o", "--out", default=None)
    ap.add_argument("--repo", default=REPO)
    args = ap.parse_args()
    out = args.out or f"{args.label}s.csv"

    raw = subprocess.run(
        ["gh", "issue", "list", "-R", args.repo, "--label", args.label, "--state", "all",
         "--limit", "1000", "--json", "number,author,createdAt,state,body,url"],
        check=True, capture_output=True, text=True).stdout
    issues = json.loads(raw)

    rows, cols = [], ["issue", "github", "created", "state"]
    for i in sorted(issues, key=lambda x: x["number"]):
        f = parse_form(i["body"])
        for k in f:
            if k not in cols:
                cols.append(k)
        rows.append({"issue": i["url"], "github": i["author"]["login"],
                     "created": i["createdAt"][:10], "state": i["state"], **f})
    cols.append("issue")  # keep link last too, handy in Excel
    cols = list(dict.fromkeys(cols))
    with open(out, "w", newline="", encoding="utf-8-sig") as fh:  # BOM so Excel reads UTF-8
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} {args.label} issues -> {out}")


if __name__ == "__main__":
    main()

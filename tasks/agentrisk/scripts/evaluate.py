"""Check and score a predictions file against dev.

Usage:
    python tasks/agentrisk/scripts/evaluate.py outputs/agentrisk/tfidf_dev.jsonl

Prediction format (one JSON object per line):
    {"example_id": "AGENTRISK-002", "risk_severity": 3,
     "risk_domains": ["Privacy / Confidentiality"],
     "risk_drivers": ["Authorization / Consent Failure"]}

This is our internal format. The official submission format will be announced
by the organizers before the evaluation period.
"""
import argparse
import sys

from common import load_jsonl, load_split, score, validate_prediction


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("predictions")
    ap.add_argument("--split", default="dev")
    args = ap.parse_args()

    preds = load_jsonl(args.predictions)
    bad = 0
    for p in preds:
        errs = validate_prediction(p)
        if errs:
            bad += 1
            if bad <= 10:
                print(f"{p.get('example_id')}: {'; '.join(errs)}")
    if bad:
        print(f"{bad} invalid rows")
    gold = load_split(args.split)
    print(score(gold, {p["example_id"]: p for p in preds}))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

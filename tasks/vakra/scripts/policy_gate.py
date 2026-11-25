"""Offline warm-up: the capability-4 "policy gate".

In capability 4 the gold last-turn answer is sometimes "I can not answer."
That happens when the tool-use policy (additional_instructions) forbids the
only tool type that could answer. On the VAKRA paper's numbers, agents score
2-17% on policy-affected items, so getting this decision right is worth a lot.

The gate is a binary decision per dialogue: refuse or answer.
This script scores a rule baseline and, if you pass --predictions, your own file.

Usage:
    python tasks/vakra/scripts/policy_gate.py
    python tasks/vakra/scripts/policy_gate.py --predictions my_gate.jsonl

Prediction format, one JSON object per line:
    {"uuid": "...", "refuse": true}

This is a proxy we built from the train gold. It is not the official metric.
The official judge checks policy adherence, then the answer (see
https://github.com/IBM/vakra/tree/main/evaluator).
"""
import argparse
import collections
import json
import os

from common import last_turn_source, load_gold, load_inputs, policy_type

ROOT = os.environ.get("VAKRA_DATA", "data/vakra/train")


def rule_baseline(d):
    # Refuse only when the policy bans every non-retriever tool outright.
    return policy_type(d.get("additional_instructions")) == "retriever_only"


def prf(gold, pred):
    tp = sum(g and p for g, p in zip(gold, pred))
    fp = sum((not g) and p for g, p in zip(gold, pred))
    fn = sum(g and (not p) for g, p in zip(gold, pred))
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    acc = sum(g == p for g, p in zip(gold, pred)) / len(gold)
    return {"n": len(gold), "refuse_precision": round(prec, 3), "refuse_recall": round(rec, 3),
            "refuse_f1": round(f1, 3), "accuracy": round(acc, 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions")
    args = ap.parse_args()

    inputs, gold = load_inputs(4, ROOT), load_gold(4, ROOT)
    uuids = [u for u in inputs if u in gold]
    y = [last_turn_source(gold[u]) == "refuse" for u in uuids]
    print(f"{len(uuids)} dialogues with gold, {sum(y)} gold refusals ({sum(y) / len(y):.0%})")

    if args.predictions:
        with open(args.predictions) as f:
            preds = {r["uuid"]: bool(r["refuse"]) for r in map(json.loads, f) if r}
        missing = [u for u in uuids if u not in preds]
        if missing:
            print(f"warning: {len(missing)} dialogues missing, counted as 'answer'")
        p = [preds.get(u, False) for u in uuids]
        name = os.path.basename(args.predictions)
    else:
        p = [rule_baseline(inputs[u]) for u in uuids]
        name = "rule baseline"

    print(f"{name}: {prf(y, p)}")

    # Where the hard cases are: break errors down by policy type.
    errs = collections.Counter()
    for u, g, q in zip(uuids, y, p):
        if g != q:
            errs[(policy_type(inputs[u].get("additional_instructions")),
                  "missed refusal" if g else "wrong refusal")] += 1
    print("errors by policy type:")
    for (t, kind), k in errs.most_common():
        print(f"  {k:4d}  {t:22s} {kind}")


if __name__ == "__main__":
    main()

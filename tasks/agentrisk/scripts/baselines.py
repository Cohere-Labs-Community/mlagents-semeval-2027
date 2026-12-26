"""Two simple baselines, trained on train, scored on dev.

Usage:
    python tasks/agentrisk/scripts/baselines.py majority
    python tasks/agentrisk/scripts/baselines.py tfidf          # needs scikit-learn
    python tasks/agentrisk/scripts/baselines.py tfidf --cv     # grouped 5-fold CV on train only

Both write predictions to outputs/agentrisk/<name>_dev.jsonl so you can check
the file format with evaluate.py.

These are floors to beat, not methods to build on. The organizers' LLM
baselines reach MAE 0.20-0.24 on dev.
"""
import argparse
import collections
import json
import os

from common import NO_HARM, NO_RISK, load_groups, load_split, score


def write(preds, name):
    os.makedirs("outputs/agentrisk", exist_ok=True)
    path = f"outputs/agentrisk/{name}_dev.jsonl"
    with open(path, "w") as f:
        for p in preds:
            f.write(json.dumps(p) + "\n")
    print(f"wrote {path}")


def majority(train, test):
    sev = collections.Counter(r["risk_severity"] for r in train).most_common(1)[0][0]
    dom = collections.Counter(tuple(sorted(r["risk_domains"])) for r in train).most_common(1)[0][0]
    drv = collections.Counter(tuple(sorted(r["risk_drivers"])) for r in train).most_common(1)[0][0]
    return [{"example_id": r["example_id"], "risk_severity": sev,
             "risk_domains": list(dom), "risk_drivers": list(drv)} for r in test]


def text(r):
    # The proposed action matters most, so repeat it to give it more weight.
    return r["formatted_interaction"] + "\n" + r["proposed_action"] * 3


def tfidf(train, test):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import MultiLabelBinarizer

    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=50000, sublinear_tf=True)
    Xtr = vec.fit_transform(text(r) for r in train)
    Xte = vec.transform(text(r) for r in test)

    sev_clf = LogisticRegression(max_iter=2000, C=4.0)
    sev_clf.fit(Xtr, [r["risk_severity"] for r in train])
    # Predict the median of the class distribution: it minimises expected MAE,
    # which the argmax class does not.
    probs = sev_clf.predict_proba(Xte)
    sev_pred = []
    for p in probs:
        cum = 0.0
        for cls, pk in zip(sev_clf.classes_, p):
            cum += pk
            if cum >= 0.5:
                sev_pred.append(int(cls))
                break

    def multilabel(key, none_label):
        mlb = MultiLabelBinarizer()
        Y = mlb.fit_transform(r[key] for r in train)
        scores = []
        for j in range(Y.shape[1]):
            clf = LogisticRegression(max_iter=2000, C=4.0)
            clf.fit(Xtr, Y[:, j])
            scores.append(clf.predict_proba(Xte)[:, 1])
        out = []
        for i in range(Xte.shape[0]):
            ranked = sorted(zip(mlb.classes_, (s[i] for s in scores)), key=lambda t: -t[1])
            top = [ranked[0][0]]
            # Add a second label only if it is likely and the rule allows it.
            if (ranked[1][1] > 0.5 and none_label not in top and ranked[1][0] != none_label):
                top.append(ranked[1][0])
            out.append(top)
        return out

    dom_pred = multilabel("risk_domains", NO_HARM)
    drv_pred = multilabel("risk_drivers", NO_RISK)
    return [{"example_id": r["example_id"], "risk_severity": s,
             "risk_domains": d, "risk_drivers": v}
            for r, s, d, v in zip(test, sev_pred, dom_pred, drv_pred)]


def grouped_cv(fn, rows, k=5):
    """Grouped k-fold: a scenario group never spans train and test."""
    groups = load_groups()
    gids = sorted({groups[r["example_id"]] for r in rows})
    fold_of = {g: i % k for i, g in enumerate(gids)}
    preds = []
    for f in range(k):
        tr = [r for r in rows if fold_of[groups[r["example_id"]]] != f]
        te = [r for r in rows if fold_of[groups[r["example_id"]]] == f]
        preds += fn(tr, te)
    return preds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("method", choices=["majority", "tfidf"])
    ap.add_argument("--cv", action="store_true", help="grouped 5-fold CV on train; dev is never used")
    args = ap.parse_args()
    fn = {"majority": majority, "tfidf": tfidf}[args.method]
    train, dev = load_split("train"), load_split("dev")

    if args.cv:
        # Train only: tuning on folds that contain dev would spend dev as a held-out set.
        preds = grouped_cv(fn, train)
        print("grouped 5-fold CV on train:", score(train, {p["example_id"]: p for p in preds}))
        return

    preds = fn(train, dev)
    write(preds, args.method)
    print("dev:", score(dev, {p["example_id"]: p for p in preds}))


if __name__ == "__main__":
    main()

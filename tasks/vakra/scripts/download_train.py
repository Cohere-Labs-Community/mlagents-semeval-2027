"""Download the public VAKRA train split (task JSON only, no databases).

Usage:
    python tasks/vakra/scripts/download_train.py --inputs-only          # ~1.4 MB + 334 MB (cap 4)
    python tasks/vakra/scripts/download_train.py --capability 4         # cap 4 input+output, ~1 GB
    python tasks/vakra/scripts/download_train.py --capability 3 1

Sizes of the output (gold) folders, which hold full tool responses:
    cap 1: 562 MB   cap 2: 2.9 GB   cap 3: 0.4 MB   cap 4: 683 MB

This is enough for the offline warm-up. To actually RUN an agent you need the
full environment from https://github.com/IBM/vakra (`make download`, ~35 GB,
plus Docker). See tasks/vakra/README.md.
"""
import argparse
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

DS = "ibm-research/VAKRA"
API = f"https://huggingface.co/api/datasets/{DS}/tree/main/train?recursive=true"
RESOLVE = f"https://huggingface.co/datasets/{DS}/resolve/main"
CAPS = {1: "capability_1_bi_apis", 2: "capability_2_dashboard_apis",
        3: "capability_3_multihop_reasoning", 4: "capability_4_multiturn"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--capability", type=int, nargs="+", default=[1, 2, 3, 4])
    ap.add_argument("--inputs-only", action="store_true")
    ap.add_argument("--out", default="data/vakra")
    args = ap.parse_args()

    files = [f for f in json.load(urllib.request.urlopen(API)) if f["type"] == "file"]
    want = {CAPS[c] for c in args.capability}
    todo = []
    for f in files:
        parts = f["path"].split("/")  # train/<cap>/<input|output>/<domain>.json
        if len(parts) != 4 or parts[1] not in want:
            continue
        if args.inputs_only and parts[2] != "input":
            continue
        todo.append(f)
    total = sum(f.get("size", 0) for f in todo) / 1e6
    print(f"downloading {len(todo)} files, {total:,.0f} MB")

    def get(f):
        dest = os.path.join(args.out, f["path"])
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.exists(dest) and os.path.getsize(dest) == f.get("size"):
            return
        urllib.request.urlretrieve(f"{RESOLVE}/{f['path']}", dest)

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(get, todo))
    print(f"done -> {args.out}/train/")


if __name__ == "__main__":
    main()

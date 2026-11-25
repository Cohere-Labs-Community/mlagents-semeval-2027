"""Print the facts about the VAKRA train split that matter for building an agent.

Usage:
    python tasks/vakra/scripts/explore.py                # all capabilities you downloaded
    python tasks/vakra/scripts/explore.py --capability 4

Needs the gold (output) files, see download_train.py.
"""
import argparse
import collections
import glob
import json
import os
import statistics

from common import CAPS, last_turn_source, load_inputs, policy_type

ROOT = os.environ.get("VAKRA_DATA", "data/vakra/train")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--capability", type=int, nargs="+", default=[1, 2, 3, 4])
    args = ap.parse_args()

    for c in args.capability:
        cap = CAPS[c]
        files = sorted(glob.glob(f"{ROOT}/{cap}/output/*.json"))
        if not files:
            print(f"== cap {c}: no gold files under {ROOT}/{cap}/output, skipping")
            continue
        n, turns, calls, names, src = 0, [], [], collections.Counter(), collections.Counter()
        domains = set()
        for f in files:
            for d in json.load(open(f)):
                n += 1
                domains.add(d["domain"])
                turns.append(len(d["output"]))
                seq = d["output"][-1]["sequence"]
                seq = seq[0] if isinstance(seq, list) else seq
                tc = seq.get("tool_call", [])
                calls.append(len(tc))
                names.update(t["name"] for t in tc)
                src[last_turn_source(d)] += 1
        print(f"== cap {c} ({cap})")
        print(f"   {n} dialogues, {len(domains)} domains, turns mean {statistics.mean(turns):.2f} "
              f"(max {max(turns)})")
        print(f"   gold tool calls in last turn: mean {statistics.mean(calls):.2f}, max {max(calls)}")
        print(f"   distinct tool names in gold: {len(names)}; top: {names.most_common(4)}")
        print(f"   last-turn answer source: {dict(src)}")

        if c == 4:
            inputs = load_inputs(4, ROOT)
            gold = {}
            for f in files:
                for d in json.load(open(f)):
                    gold[d["uuid"]] = last_turn_source(d)
            tab = collections.Counter()
            for u, d in inputs.items():
                if u in gold:
                    tab[(policy_type(d.get("additional_instructions") or ""), gold[u])] += 1
            print("   policy type x gold last-turn source:")
            for (p, s), k in sorted(tab.items()):
                print(f"     {k:4d}  {p:32s} -> {s}")


if __name__ == "__main__":
    main()

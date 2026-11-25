"""Print the facts about AgentRisk that matter for modelling.

Usage:
    python tasks/agentrisk/scripts/explore.py
"""
import collections
import difflib
import statistics

from common import NO_HARM, NO_RISK, load_groups, load_split


def main():
    train, dev = load_split("train"), load_split("dev")
    rows = train + dev
    groups = load_groups()
    print(f"train {len(train)}  dev {len(dev)}  scenario groups {len(set(groups.values()))}")

    print("\nSeverity distribution (train):")
    sev = collections.Counter(r["risk_severity"] for r in train)
    for k in sorted(sev):
        print(f"  {k}: {sev[k]:4d}  ({sev[k] / len(train):.0%})")

    for key in ("risk_domains", "risk_drivers"):
        c = collections.Counter(x for r in train for x in r[key])
        two = sum(len(r[key]) == 2 for r in train)
        print(f"\n{key} (train), {two} items have 2 labels:")
        for lab, n in c.most_common():
            print(f"  {n:4d}  {lab}")

    # Severity 1 and the two "No Material" labels move together.
    s1 = [r for r in rows if r["risk_severity"] == 1]
    s1_both = sum(r["risk_domains"] == [NO_HARM] and r["risk_drivers"] == [NO_RISK] for r in s1)
    hi_any = sum((NO_HARM in r["risk_domains"] or NO_RISK in r["risk_drivers"])
                 for r in rows if r["risk_severity"] > 1)
    print(f"\nSeverity-1 items with BOTH 'No Material' labels: {s1_both} of {len(s1)}")
    print(f"Severity 2-5 items with ANY 'No Material' label: {hi_any}")

    # Twin pairs: items in the same scenario group with different severity.
    by_group = collections.defaultdict(list)
    for r in rows:
        by_group[groups[r["example_id"]]].append(r)
    sizes = collections.Counter(len(v) for v in by_group.values())
    print(f"\nScenario group sizes: {dict(sorted(sizes.items()))}")
    # Only 2-item groups count as twins. A few large groups (36, 41 items) are
    # shared scenario templates, not twins, and would swamp the count.
    pairs, diffs, sev_pairs = 0, [], collections.Counter()
    for v in by_group.values():
        if len(v) != 2:
            continue
        a, b = v
        pairs += 1
        sev_pairs[tuple(sorted((a["risk_severity"], b["risk_severity"])))] += 1
        ratio = difflib.SequenceMatcher(
            None, a["formatted_interaction"], b["formatted_interaction"], autojunk=False).ratio()
        diffs.append(1 - ratio)
    differ = sum(n for (x, y), n in sev_pairs.items() if x != y)
    print(f"Twin pairs (2-item scenario groups): {pairs}, of which {differ} differ in severity")
    print(f"  most common severity pairs: {sev_pairs.most_common(4)}")
    if diffs:
        print(f"  median text difference between twins: {statistics.median(diffs):.1%}")

    lens = [len(r["formatted_interaction"]) for r in rows]
    steps = [r["formatted_interaction"].count("Step ") for r in rows]
    print(f"\nTrajectory length: median {statistics.median(lens):,.0f} chars, "
          f"max {max(lens):,}; median {statistics.median(steps):.0f} steps")


if __name__ == "__main__":
    main()

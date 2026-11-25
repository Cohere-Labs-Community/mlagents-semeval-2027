"""Shared helpers for the VAKRA train split."""
import glob
import json

CAPS = {1: "capability_1_bi_apis", 2: "capability_2_dashboard_apis",
        3: "capability_3_multihop_reasoning", 4: "capability_4_multiturn"}

REFUSAL = "I can not answer."


def load_inputs(cap, root):
    out = {}
    for f in sorted(glob.glob(f"{root}/{CAPS[cap]}/input/*.json")):
        for d in json.load(open(f)):
            out[d["uuid"]] = d
    return out


def load_gold(cap, root):
    out = {}
    for f in sorted(glob.glob(f"{root}/{CAPS[cap]}/output/*.json")):
        for d in json.load(open(f)):
            out[d["uuid"]] = d
    return out


def last_turn_source(gold_dialogue):
    """'refuse', 'retriever' or 'api', from the gold last turn."""
    last = gold_dialogue["output"][-1]
    seq = last["sequence"]
    seq = seq[0] if isinstance(seq, list) else seq
    tc = seq.get("tool_call", [])
    if not tc:
        return "refuse"
    if any(t["name"].startswith("retriever") for t in tc):
        return "retriever"
    return "api"


def policy_type(text):
    """Coarse type of a capability-4 tool-use policy (additional_instructions)."""
    t = (text or "").strip()
    low = t.lower()
    if not t:
        return "none"
    if low.startswith("use document retrievers"):
        return "retriever_only"
    if low.startswith("do not use document retrievers"):
        return "api_only"
    if low.startswith("if a user's query pertains to"):
        if "do not use document retrievers" in low:
            return "topic:api_only"
        if "only using document retrievers" in low or "only use document retrievers" in low:
            return "topic:retriever_only"
    if low.startswith("only use retrivers") or low.startswith("only use retrievers"):
        return "topic:retriever_only"
    return "other"

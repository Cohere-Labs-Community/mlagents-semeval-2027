"""Download the AgentRisk train/dev data from Hugging Face.

Usage:
    python tasks/agentrisk/scripts/download.py            # saves to data/agentrisk/

Uses only the Python standard library. The dataset is public, no token needed.
"""
import argparse
import os
import urllib.request

REPO = "https://huggingface.co/datasets/AgentRisk/agentrisk-data-2027/resolve/main"
FILES = [
    "README.md",
    "data/train.jsonl",
    "data/dev.jsonl",
    "metadata/split_manifest.jsonl",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/agentrisk")
    args = ap.parse_args()
    for f in FILES:
        dest = os.path.join(args.out, f)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        urllib.request.urlretrieve(f"{REPO}/{f}", dest)
        print(f"saved {dest} ({os.path.getsize(dest):,} bytes)")


if __name__ == "__main__":
    main()

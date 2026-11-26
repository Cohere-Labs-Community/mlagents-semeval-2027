"""Create the Google Forms in admin/forms.json with the Google Forms API.

One-time setup (run yourself; uses your own Google account):
    gcloud projects create <new-project-id>
    gcloud services enable forms.googleapis.com --project <new-project-id>
    gcloud auth application-default login --scopes=https://www.googleapis.com/auth/forms.body,https://www.googleapis.com/auth/drive.file,https://www.googleapis.com/auth/cloud-platform
    gcloud auth application-default set-quota-project <new-project-id>

Then:
    python admin/create_forms.py --dry-run     # print the API requests, send nothing
    python admin/create_forms.py               # create and publish both forms
    python admin/create_forms.py --only signup

The forms land in your Google Drive. The API can't set these, so do them by
hand once in each form: Settings > Responses > collect email addresses and
allow response editing; Responses > Link to Sheets; Settings > Presentation >
confirmation message (text is in admin/forms.md).

Standard library only.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

API = "https://forms.googleapis.com/v1/forms"
SPEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "forms.json")


def item_request(item, index):
    """Turn one spec item into a Forms API createItem request."""
    body = {"title": item["title"]}
    if item.get("help"):
        body["description"] = item["help"]
    t = item["type"]
    if t == "text":
        body["textItem"] = {}
    elif t == "page":
        body["pageBreakItem"] = {}
    else:
        q = {"required": bool(item.get("required"))}
        if t in ("short", "paragraph"):
            q["textQuestion"] = {"paragraph": t == "paragraph"}
        elif t in ("radio", "checkbox"):
            q["choiceQuestion"] = {
                "type": "RADIO" if t == "radio" else "CHECKBOX",
                "options": [{"value": o} for o in item["options"]],
            }
        else:
            raise ValueError(f"unknown item type {t!r} in {item['title']!r}")
        body["questionItem"] = {"question": q}
    return {"createItem": {"item": body, "location": {"index": index}}}


def build_requests(form):
    reqs = [{"updateFormInfo": {"info": {"description": form["description"]},
                                "updateMask": "description"}}]
    reqs += [item_request(it, i) for i, it in enumerate(form["items"])]
    return reqs


def token():
    try:
        return subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            check=True, capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError) as e:
        sys.exit(f"could not get a Google token from gcloud; run the one-time setup first ({e})")


def call(method, url, tok, body=None):
    req = urllib.request.Request(
        url, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {url} failed: {e.code}\n{e.read().decode()[:2000]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", choices=["signup", "warmup"])
    args = ap.parse_args()

    forms = json.load(open(SPEC))["forms"]
    if args.only:
        forms = [f for f in forms if f["key"] == args.only]

    if args.dry_run:
        for f in forms:
            reqs = build_requests(f)
            print(f"== {f['title']}: 1 create + {len(reqs)} batch requests")
            print(json.dumps(reqs[:3], indent=1))
        return

    tok = token()
    for f in forms:
        created = call("POST", API, tok, {"info": {"title": f["title"], "documentTitle": f["title"]}})
        fid = created["formId"]
        call("POST", f"{API}/{fid}:batchUpdate", tok, {"requests": build_requests(f)})
        # Forms made through the API start unpublished; publish and open for responses.
        call("POST", f"{API}/{fid}:setPublishSettings", tok, {
            "publishSettings": {"publishState": {"isPublished": True, "isAcceptingResponses": True}},
            "updateMask": "publishState"})
        print(f"{f['key']}:")
        print(f"  edit:  https://docs.google.com/forms/d/{fid}/edit")
        print(f"  share: {created.get('responderUri', f'https://docs.google.com/forms/d/{fid}/viewform')}")


if __name__ == "__main__":
    main()

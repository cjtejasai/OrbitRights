"""Civilian environmental dataset license review, not legal advice."""
import argparse
import json
from datetime import date
from pathlib import Path

ACTIONS = {"internal_research", "publish_aggregate", "share_raw"}

def review(licenses, requests, today):
    by_id = {}
    for item in licenses:
        key = item["dataset"]
        if key in by_id:
            raise ValueError("duplicate dataset: " + key)
        by_id[key] = item
    reports = []
    for req in requests:
        item = by_id.get(req["dataset"])
        action = req["action"]
        reasons = []
        decision = "review_required"
        if action not in ACTIONS:
            reasons.append("unknown action")
        elif not item:
            reasons.append("missing license")
        else:
            expiry = date.fromisoformat(item["expires"])
            if expiry < today:
                reasons.append("expired license")
                decision = "blocked"
            elif action in item.get("prohibited", []):
                reasons.append("explicit restriction")
                decision = "blocked"
            elif not item.get("source") or not item.get("reviewed_by"):
                reasons.append("missing source or reviewer")
            elif action not in item.get("allowed", []):
                reasons.append("permission not documented")
            elif req.get("audience") not in item.get("audiences", []):
                reasons.append("audience not documented")
            elif item.get("attribution_required") and not req.get("attribution"):
                reasons.append("missing attribution")
            else:
                decision = "ready_for_human_review"
                reasons.append("documented checks passed")
        reports.append({"request": req["id"], "dataset": req["dataset"],
                        "decision": decision, "reasons": reasons,
                        "source": item.get("source") if item else None})
    return reports

def main():
    p = argparse.ArgumentParser()
    p.add_argument("licenses", type=Path)
    p.add_argument("requests", type=Path)
    p.add_argument("--as-of", type=date.fromisoformat, required=True)
    args = p.parse_args()
    try:
        report = review(json.loads(args.licenses.read_text()),
                        json.loads(args.requests.read_text()), args.as_of)
    except (ValueError, KeyError, TypeError, OSError) as e:
        p.error(str(e))
    print(json.dumps(report, indent=2))
if __name__ == "__main__":
    main()

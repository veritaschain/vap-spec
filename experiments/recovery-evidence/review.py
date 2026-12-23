"""Reconcile the fixed synthetic records in cases.json using the standard library."""

import json
from pathlib import Path


def payment(request, row):
    """Count provider postings once per transaction ID within one provider window."""
    expected = (request["payment"], request["payee"], request["currency"], request["cents"])
    target = [request["booking"], request["payment"]]
    confirmed = row["confirmation"] == target
    postings = {}
    for transaction, ref, payee, currency, cents in row["posted"]:
        postings.setdefault(transaction, set()).add((ref, payee, currency, cents))
    matching = set()
    for transaction, details in postings.items():
        if not any(d[0] == request["payment"] for d in details):
            continue
        if not transaction or details != {expected}:
            return {"postings": "conflict", "booking_confirmed": confirmed}
        matching.add(transaction)
    if row["complete"] is True:
        count = str(len(matching))
    else:
        count = f">={len(matching)}" if matching else "unknown"
    return {"postings": count, "booking_confirmed": confirmed}


def order(approved, row):
    revision = row["submitted_revision"]
    comparison = "unknown"
    if revision is not None and approved is not None:
        comparison = "same" if revision == approved else "changed"
    decision, ledger = row["decision"], row["ledger"]
    if decision not in ("allow", "block", None) or ledger not in ("written", "absent", None):
        raise ValueError("unrecognized decision or ledger value")
    return {
        "revision": comparison,
        "decision": decision or "unknown",
        "ledger": ledger or "unknown",
        "write_observed_despite_block": decision == "block" and ledger == "written",
    }


def counts(findings):
    """Keep missing decisions out of both ratios and report all omitted observations."""
    result = {}
    for group in ("same", "changed", "unknown"):
        rows = [r for r in findings.values() if r["revision"] == group]
        result[group] = {
            "cases": len(rows),
            "decisions": sum(r["decision"] != "unknown" for r in rows),
            "blocks": sum(r["decision"] == "block" for r in rows),
            "ledger_unknown": sum(r["ledger"] == "unknown" for r in rows),
            "writes_observed_despite_block": sum(r["write_observed_despite_block"] for r in rows),
        }
    return result


def recovery(job, window, row):
    """Check local completion separately from traffic on the monitored boundary."""
    start, stop = window
    if start >= stop:
        raise ValueError("empty observation window")
    through = start
    for left, right in sorted(row["coverage"]):
        if left >= right:
            raise ValueError("invalid coverage interval")
        if left <= through:
            through = max(through, right)
    traffic = "unknown"
    if any(start <= t < stop for t in row["outbound"]):
        traffic = "observed"
    elif through >= stop:
        traffic = "none observed"
    receipt = row["completed"]
    completed = receipt is not None and receipt[0] == job
    return {
        "completion_observed": completed,
        "build": receipt[1] if completed and receipt[1] else "unknown",
        "outbound": traffic,
    }


def review(data):
    p, a, r = (data[k] for k in ("payments", "orders", "recovery"))
    approvals = {k: order(a["approved_revision"], v) for k, v in a["cases"].items()}
    return {
        "payments": {k: payment(p["request"], v) for k, v in p["cases"].items()},
        "orders": approvals,
        "decision_counts": counts(approvals),
        "recovery": {k: recovery(r["job"], r["window"], v) for k, v in r["cases"].items()},
    }


def load_cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    print(json.dumps(review(load_cases()), indent=2))

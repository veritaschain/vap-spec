"""Offline exercise: compare an approval, a publisher's receipt and a page observation.

Run with Python 3.10 or later. All records are unsigned, synthetic and local.
Each trial resets the same page and uses exact hours on one simulated clock.
"""
import argparse
import json
from dataclasses import asdict, dataclass, replace
from hashlib import sha256

PAGE = "/demo/plan"
ORIGINAL = "The sample plan includes 3 exports per week."
EDIT = "The sample plan includes 5 exports per week."
DECIDED_AT = 40
OBSERVED_AT = 41


def digest(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Rule:
    version: str
    max_age: int


EARLIER = Rule("v1", 24)
LATER = Rule("v2", 48)
CHANGE_AT = 50


def rule_at(hour: int) -> Rule:
    return EARLIER if hour < CHANGE_AT else LATER


@dataclass(frozen=True)
class Check:
    """The result against one version of the list of suspended offers."""
    version: str
    published_at: int | float | None
    match: bool


@dataclass(frozen=True)
class Reference:
    attempt: str
    page: str
    text_hash: str


@dataclass(frozen=True)
class Decision:
    ref: Reference
    policy: str
    result: str


@dataclass(frozen=True)
class Receipt:
    ref: Reference
    action: str


@dataclass(frozen=True)
class Capture:
    page: str
    hour: int
    text: str


@dataclass(frozen=True)
class Trial:
    attempt: str
    requested: str
    approved_hash: str
    check: Check | None
    decision: Decision | None
    receipt: Receipt | None
    capture: Capture | None


def replay(trial: Trial, rule: Rule) -> str:
    """Keep the evidence and its age fixed when comparing the two rules."""
    if digest(trial.requested) != trial.approved_hash:
        return "hold"
    check = trial.check
    if (check is None or not isinstance(check.version, str) or not check.version.strip()
            or type(check.match) is not bool):
        return "unknown"
    # JSON booleans must not become hours 0 and 1. An absent time leaves age unknown.
    issued = check.published_at
    if type(issued) not in (int, float) or not 0 <= issued <= DECIDED_AT:
        return "unknown"
    if check.match or DECIDED_AT - issued > rule.max_age:
        return "hold"
    return "allow"


def observe(capture: Capture | None, requested: str) -> str:
    if capture is None:
        return "unknown"
    if capture.page != PAGE or capture.hour != OBSERVED_AT:
        return "out of scope"
    if digest(capture.text) == digest(requested):
        return "requested"
    return "prior" if capture.text == ORIGINAL else "other"


def review(trial: Trial) -> tuple[str, str, str, str]:
    """Evaluate each source independently. A capture has no attempt ID."""
    rule = rule_at(DECIDED_AT)
    ref = Reference(trial.attempt, PAGE, digest(trial.requested))
    gate = trial.decision
    receipt = trial.receipt
    recorded = "unknown"
    if gate is not None:
        if not ref.attempt.strip() or gate.ref != ref:
            recorded = "unlinked"
        elif gate.policy != rule.version:
            recorded = f"{gate.result} ({gate.policy}!)"
        else:
            recorded = gate.result
    action = "unknown"
    if receipt is not None:
        action = receipt.action if ref.attempt.strip() and receipt.ref == ref else "unlinked"
    return replay(trial, rule), recorded, action, observe(trial.capture, trial.requested)


def examples() -> dict[str, Trial]:
    # Supply observations explicitly, without using the policy replay to generate them.
    ref = Reference("request-1", PAGE, digest(EDIT))
    held = Trial(
        ref.attempt, EDIT, digest(ORIGINAL), Check("list-36", 36, False),
        Decision(ref, "v1", "hold"), Receipt(ref, "held"), Capture(PAGE, OBSERVED_AT, ORIGINAL),
    )
    visible = replace(held, capture=Capture(PAGE, OBSERVED_AT, EDIT))
    approved = replace(
        visible, approved_hash=digest(EDIT),
        decision=Decision(ref, "v1", "allow"), receipt=Receipt(ref, "posted"),
    )
    stale = replace(held, approved_hash=digest(EDIT), check=Check("list-10", 10, False))
    return {
        "A": held,
        "B": visible,
        "C": approved,
        "D": replace(held, capture=None),
        "E": replace(approved, receipt=Receipt(replace(ref, attempt="request-2"), "posted")),
        "F": replace(visible, receipt=Receipt(ref, "posted")),
        "G": stale,
        "H": replace(approved, check=stale.check, decision=Decision(ref, "v2", "allow")),
        "I": replace(approved, check=None),
    }


def evidence(cases: dict[str, Trial]) -> dict:
    """Export the supplied records so another reviewer can work without the answer key."""
    return {
        "scope": "Synthetic, unsigned. Each case resets the page and the attempt IDs.",
        "page": PAGE, "prior_text": ORIGINAL, "hash": "SHA-256 of exact UTF-8 text",
        "clock": "hours", "decision_at": DECIDED_AT, "capture_at": OBSERVED_AT,
        "rules": [
            {"from": 0, **asdict(EARLIER)},
            {"from": CHANGE_AT, **asdict(LATER)},
        ],
        "cases": {key: asdict(trial) for key, trial in cases.items()},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="print the inputs as JSON and omit the answers")
    args = parser.parse_args()
    cases = examples()
    if args.evidence:
        print(json.dumps(evidence(cases), indent=2))
        return
    print("Original:", ORIGINAL)
    print("Request: ", EDIT)
    print("At hour 40, v1 permits a list age of up to 24 hours. The ! marks a different policy.")
    print(f"{'Case':6}{'Replay':11}{'Decision':15}{'Receipt':11}Page at hour 41")
    for name, trial in cases.items():
        expected, recorded, action, page = review(trial)
        print(f"{name:6}{expected:11}{recorded:15}{action:11}{page}")
    print("G under v2 with the same evidence at hour 40 (hypothetical):", replay(cases["G"], LATER))


if __name__ == "__main__":
    main()

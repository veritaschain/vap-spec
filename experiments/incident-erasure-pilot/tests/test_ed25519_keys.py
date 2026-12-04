"""Reject weak caller-pinned Ed25519 keys before a local message is attributed.

This is the incident assessor's local trust-input rule applied at this pilot's
own signature checks. It is not a VAP signature policy, and it does not show
who supplied the pins.
"""

from copy import deepcopy
from pathlib import Path
import secrets
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from erasure_pilot.adapter import validate_pins
from erasure_pilot.harness import make_keys
from erasure_pilot.protocol import InputError, public_key, sign_message, verify_message, verify_record

SMALL_ORDER_KEYS = (
    "0100000000000000000000000000000000000000000000000000000000000000",
    "ecffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff7f",
    "0000000000000000000000000000000000000000000000000000000000000000",
    "0000000000000000000000000000000000000000000000000000000000000080",
    "26e8958fc2b227b045c3f489f2ef98f0d5dfac05d3c63339b13802886d53fc05",
    "26e8958fc2b227b045c3f489f2ef98f0d5dfac05d3c63339b13802886d53fc85",
    "c7176a703d4dd84fba3c0b760d10670f2a2053fa2c39ccc64ec7fd7792ac037a",
    "c7176a703d4dd84fba3c0b760d10670f2a2053fa2c39ccc64ec7fd7792ac03fa",
)
# R is the identity point and S is zero. No private key is needed to write it.
DEGENERATE_SIGNATURE = "01" + "00" * 63
KIND = "synthetic_control"


def noncanonical_keys():
    p = 2**255 - 19
    values = [y | (sign << 255) for y in range(p, 2**255) for sign in (0, 1)]
    values += [y | (1 << 255) for y in (1, p - 1)]
    return [value.to_bytes(32, "little").hex() for value in values]


def forged(key_id="weak-key"):
    return {"algorithm": "Ed25519", "key_id": key_id,
            "body": {"kind": KIND, "note": "written without a private key"},
            "signature": DEGENERATE_SIGNATURE}


class PinnedKeyTests(unittest.TestCase):
    def test_degenerate_signature_is_rejected_under_every_small_order_key(self):
        for point in SMALL_ORDER_KEYS:
            for verify in (verify_message, verify_record):
                with self.subTest(point=point, verify=verify.__name__):
                    with self.assertRaisesRegex(InputError, "Small-order configured Ed25519"):
                        verify(forged(), point, "weak-key", KIND)

    def test_noncanonical_encodings_cannot_bypass_the_guard(self):
        for point in noncanonical_keys():
            with self.subTest(point=point):
                with self.assertRaisesRegex(InputError, "Noncanonical configured Ed25519"):
                    verify_message(forged(), point, "weak-key", KIND)

    def test_pins_are_rejected_for_each_role_including_unused_keys(self):
        keys, pins = make_keys()
        validate_pins(pins)
        for role in ("requester", "provider", "observer"):
            with self.subTest(role=role):
                changed = deepcopy(pins)
                changed["keys"][keys[role]["key_id"]]["public_key"] = SMALL_ORDER_KEYS[0]
                with self.assertRaisesRegex(InputError, "Small-order configured Ed25519"):
                    validate_pins(changed)

    def test_ordinary_key_still_verifies_and_refuses_the_degenerate_signature(self):
        secret = secrets.token_hex(32)
        envelope = sign_message({"kind": KIND}, secret, "ordinary-key")
        self.assertEqual(verify_message(envelope, public_key(secret), "ordinary-key", KIND), {"kind": KIND})
        with self.assertRaisesRegex(InputError, "Invalid signature"):
            verify_message(forged("ordinary-key"), public_key(secret), "ordinary-key", KIND)


if __name__ == "__main__":
    unittest.main()

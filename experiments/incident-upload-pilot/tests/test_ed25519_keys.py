"""Reject weak caller-pinned Ed25519 keys before a control message is attributed.

This is the incident assessor's local trust-input rule applied at this pilot's
own signature checks. It is not a VAP signature policy, and it does not show
who supplied the configuration. No socket is opened by these tests.
"""

from dataclasses import replace
import secrets
import tempfile
import unittest

from upload_pilot.harness import SYNTHETIC_BYTES, make_case, make_keys
from upload_pilot.protocol import InputError, public_key, sign_control, verify_control
from upload_pilot.receiver import ReceiverProcess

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
            with self.subTest(point=point):
                with self.assertRaisesRegex(InputError, "Small-order configured Ed25519"):
                    verify_control(forged(), point, "weak-key", KIND)

    def test_noncanonical_encodings_cannot_bypass_the_guard(self):
        for point in noncanonical_keys():
            with self.subTest(point=point):
                with self.assertRaisesRegex(InputError, "Noncanonical configured Ed25519"):
                    verify_control(forged(), point, "weak-key", KIND)

    def test_gateway_configuration_refuses_a_weak_receiver_key(self):
        _, _, config, _ = make_case(SYNTHETIC_BYTES, "http://127.0.0.1:31337/upload")
        for point in (SMALL_ORDER_KEYS[0], noncanonical_keys()[0]):
            with self.subTest(point=point):
                with self.assertRaisesRegex(InputError, "configured Ed25519"):
                    replace(config, receiver_public=point)

    def test_receiver_refuses_a_weak_gateway_key_before_starting(self):
        keys = make_keys()
        with tempfile.TemporaryDirectory() as directory:
            for point in (SMALL_ORDER_KEYS[0], noncanonical_keys()[0]):
                with self.subTest(point=point):
                    with self.assertRaisesRegex(InputError, "configured Ed25519"):
                        ReceiverProcess(directory, gateway_public=point, gateway_key_id=keys["gateway"]["key_id"],
                                        receiver_secret=keys["receiver"]["secret"],
                                        receiver_key_id=keys["receiver"]["key_id"])

    def test_ordinary_key_still_verifies_and_refuses_the_degenerate_signature(self):
        secret = secrets.token_hex(32)
        envelope = sign_control({"kind": KIND}, secret, "ordinary-key")
        self.assertEqual(verify_control(envelope, public_key(secret), "ordinary-key", KIND), {"kind": KIND})
        with self.assertRaisesRegex(InputError, "Invalid control signature"):
            verify_control(forged("ordinary-key"), public_key(secret), "ordinary-key", KIND)


if __name__ == "__main__":
    unittest.main()

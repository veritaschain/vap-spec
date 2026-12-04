"""Current-source configured-key regressions. Historical evidence is unchanged."""
import unittest
from scope_verifier.crypto import InputError, authenticate
from scope_verifier.fixtures import base, private_key, signed, EVALUATION_TIME
from scope_verifier.verifier import verify


def rejected_keys():
    p = 2**255 - 19
    ys = [0, 1, p - 1,
          int.from_bytes(bytes.fromhex("26e8958fc2b227b045c3f489f2ef98f0d5dfac05d3c63339b13802886d53fc05"), "little"),
          int.from_bytes(bytes.fromhex("c7176a703d4dd84fba3c0b760d10670f2a2053fa2c39ccc64ec7fd7792ac037a"), "little")]
    for y in ys + list(range(p, 2**255)):
        for sign in (0, 1):
            yield (y | (sign << 255)).to_bytes(32, "little").hex()


class ConfiguredKeys(unittest.TestCase):
    def test_direct_verification_and_valid_control(self):
        envelope = signed({"kind": "event"}, "producer")
        key = private_key("producer").public_key().public_bytes_raw().hex()
        trust = {"keys": {"producer": {"roles": ["event"], "public_key": key}}}
        self.assertEqual(authenticate(envelope, trust, "event")[0], "verified")
        for weak in rejected_keys():
            with self.subTest(key=weak), self.assertRaisesRegex(InputError, "configured Ed25519 public key"):
                authenticate(envelope, {"keys": {"producer": {"roles": ["event"], "public_key": weak}}}, "event")

    def test_unused_weak_trust_entry_rejected(self):
        package, trust = base(count=3)
        trust["keys"]["unused"] = {"roles": ["unused"], "public_key": "00" * 32}
        with self.assertRaisesRegex(InputError, "configured Ed25519 public key"):
            verify(package, trust, "experimental-scope", EVALUATION_TIME, True)

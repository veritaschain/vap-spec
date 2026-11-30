"""Both gate signing domains enforce local key admission."""
import unittest
from record_gate.common import Rejected, check, public, sign


def rejected_keys():
    p = 2**255 - 19
    ys = [0, 1, p - 1,
          int.from_bytes(bytes.fromhex("26e8958fc2b227b045c3f489f2ef98f0d5dfac05d3c63339b13802886d53fc05"), "little"),
          int.from_bytes(bytes.fromhex("c7176a703d4dd84fba3c0b760d10670f2a2053fa2c39ccc64ec7fd7792ac037a"), "little")]
    for y in ys + list(range(p, 2**255)):
        for sign in (0, 1):
            yield (y | (sign << 255)).to_bytes(32, "little").hex()


class ConfiguredKeys(unittest.TestCase):
    def test_gate_rejects_weak_pins_and_retains_valid_control(self):
        seed = "42" * 32
        body = {"kind": "synthetic"}
        for research in (False, True):
            envelope = sign(body, seed, "test", research=research)
            self.assertEqual(check(envelope, public(seed), "synthetic", "test", research=research), body)
            for weak in rejected_keys():
                with self.subTest(key=weak, research=research), self.assertRaises(Rejected) as error:
                    check(envelope, weak, "synthetic", "test", research=research)
                self.assertIn("configured Ed25519 public key", str(error.exception.__cause__))

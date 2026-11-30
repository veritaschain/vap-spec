"""Collector's own current key boundaries over the frozen upstream dependencies."""
import tempfile
import unittest
from pathlib import Path
from collector_pilot.protocol import InputError, public_key, sign_control, verify_control
from collector_pilot.client import CollectorClient
from collector_pilot.collector import CollectorProcess


def rejected_keys():
    p = 2**255 - 19
    ys = [0, 1, p - 1,
          int.from_bytes(bytes.fromhex("26e8958fc2b227b045c3f489f2ef98f0d5dfac05d3c63339b13802886d53fc05"), "little"),
          int.from_bytes(bytes.fromhex("c7176a703d4dd84fba3c0b760d10670f2a2053fa2c39ccc64ec7fd7792ac037a"), "little")]
    for y in ys + list(range(p, 2**255)):
        for sign in (0, 1):
            yield (y | (sign << 255)).to_bytes(32, "little").hex()


class ConfiguredKeys(unittest.TestCase):
    def test_own_control_verifier(self):
        seed = "42" * 32
        body = {"kind": "synthetic"}
        envelope = sign_control(body, seed, "test")
        self.assertEqual(verify_control(envelope, public_key(seed), "test", "synthetic"), body)
        for weak in rejected_keys():
            with self.subTest(key=weak), self.assertRaisesRegex(InputError, "configured Ed25519 public key"):
                verify_control(envelope, weak, "test", "synthetic")

    def test_pins_rejected_before_process_or_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "not-created"
            for weak in rejected_keys():
                with self.subTest(key=weak):
                    with self.assertRaisesRegex(InputError, "configured Ed25519 public key"):
                        CollectorClient("http://127.0.0.1:12345", weak, "collector")
                    with self.assertRaisesRegex(InputError, "configured Ed25519 public key"):
                        CollectorProcess(target, collector_id="test", gateway_public=weak,
                                         gateway_key_id="gateway", collector_secret="42" * 32,
                                         collector_key_id="collector")
                    self.assertFalse(target.exists())

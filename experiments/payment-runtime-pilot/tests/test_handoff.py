"""Synthetic generation handoffs on the local journal and mock payment service."""
from contextlib import closing
import sqlite3
import unittest

from runtime_support import Harness, runtime


NEXT = {"recovery_epoch": 2, "configuration_digest": "sha256:" + "cd" * 32}


class PaymentHandoff(unittest.TestCase):
    def setUp(self):
        self.h = Harness(start=False)
        self.addCleanup(self.h.close)

    def assert_provider(self, *, posts, lookups, settled=0, failed=0):
        # Count attempts, terminal outcomes and money movements separately.
        self.assertEqual(self.h.counts(), {
            "post_attempts": posts, "lookup_attempts": lookups,
            "payments": settled + failed, "effects": settled,
            "settled_payments": settled, "failed_payments": failed,
            "balances": {"source-A": str(100000 - settled * 1250),
                         "beneficiary-A": str(settled * 1250), "beneficiary-B": "0"},
        })

    def assert_pending(self, adapter, request):
        self.assertEqual(adapter.read_status(request)["state"], "UNKNOWN")
        self.assertEqual(adapter.submit(request)["state"], "UNKNOWN")
        self.assertEqual(adapter.submit({**request, **NEXT})["state"], "CONFLICT")
        record, = adapter.snapshot()["records"]
        self.assertEqual(record["state"], "CLAIMED")
        self.assertIsNone(record["receipt_digest"])
        self.assertEqual(record["request_digest"], runtime.bytes_digest(runtime.request_bytes(request)))

    def restart(self):
        self.h.stop_provider(kill=True)
        self.h.provider_config.update(NEXT)
        self.h.start_provider()
        return self.h.adapter(**NEXT)

    def interrupt_after_commit(self, request):
        service = self.h.start_provider(barrier="after_commit")
        sender = self.h.worker(request=request, config_changes={"timeout": 20.0})
        event = service.event()
        self.assertEqual((event["event"], event["stage"]), ("barrier", "after_commit"))
        sender.kill()
        # Preserve the original bytes as a test oracle before either store rotates.
        with closing(sqlite3.connect(self.h.provider_path)) as db:
            (raw, receipt), = db.execute("SELECT request_bytes, receipt_bytes FROM payments")
        self.assertEqual(raw, runtime.request_bytes(request))
        return receipt

    def check_recovery(self, request, expected, *, settled=0, failed=0, failure_reason=None):
        original = self.interrupt_after_commit(request)
        current = self.restart()
        self.assert_pending(current, request)
        self.assert_provider(posts=1, lookups=0, settled=settled, failed=failed)
        result = current.reconcile(request)
        self.assertEqual(result["state"], expected)
        self.assertFalse(result["automatic_retry"])
        self.assertEqual(result["receipt_bytes"], original)
        payload = runtime.verify_receipt(original, runtime.request_bytes(request),
                                         current.provider_public_key, current.provider_id)
        self.assertEqual(payload["failure_reason"], failure_reason)
        # Another adapter must be able to use the persisted receipt locally.
        fresh = self.h.adapter(**NEXT)
        self.assertEqual(fresh.reconcile(request)["receipt_bytes"], original)
        self.assertEqual(fresh.submit(request)["receipt_bytes"], original)
        self.assert_provider(posts=1, lookups=1, settled=settled, failed=failed)

    def test_ph1_recover_settlement_after_rotation(self):
        self.check_recovery(self.h.request, "SETTLED", settled=1)

    def test_ph2_recover_insufficient_funds_after_rotation(self):
        self.check_recovery({**self.h.request, "amount_minor": "100001"}, "FAILED",
                            failed=1, failure_reason="insufficient_funds")

    def paused_sender(self):
        self.h.start_provider()
        sender = self.h.worker(barrier="after_claim")
        event = sender.event()
        self.assertEqual((event["event"], event["stage"]), ("barrier", "after_claim"))
        return sender

    def check_miss(self, current):
        result = current.reconcile(self.h.request)
        self.assertEqual((result["state"], result["reason"]), ("UNKNOWN", "read_only_lookup_http_404"))
        self.assertFalse(result["automatic_retry"])
        self.assert_pending(current, self.h.request)
        self.assert_provider(posts=0, lookups=1)

    def test_ph3_killed_claim_owner_leaves_no_receipt_after_rotation(self):
        self.paused_sender().kill()
        self.check_miss(self.restart())

    def test_ph4_journal_rotation_alone_allows_late_effect_after_miss(self):
        sender = self.paused_sender()
        current = self.h.adapter(**NEXT)
        self.check_miss(current)
        sender.release()
        late = sender.result()
        self.assertEqual(late["state"], "SETTLED")
        self.assertIsInstance(late["receipt_bytes"], bytes)
        observed = current.read_status(self.h.request)
        self.assertEqual(observed["state"], "SETTLED")
        self.assertEqual(observed["receipt_bytes"], late["receipt_bytes"])
        self.assert_provider(posts=1, lookups=1, settled=1)

    def test_ph5_provider_rotation_blocks_late_effect_on_original_listener(self):
        sender = self.paused_sender()
        current = self.h.adapter(**NEXT)
        self.check_miss(current)
        # Leave the old listener reachable. A second listener advances the same
        # provider store, so a connection failure cannot masquerade as fencing.
        self.h.provider_config.update(NEXT)
        self.h.start_provider()
        sender.release()
        late = sender.result()
        self.assertEqual((late["state"], late["reason"]), ("UNKNOWN", "provider_http_400_claim_retained"))
        self.assert_pending(current, self.h.request)
        self.assert_provider(posts=1, lookups=1)

    def test_ph6_replacing_both_identifiers_creates_a_second_effect(self):
        original = self.interrupt_after_commit(self.h.request)
        current = self.restart()
        self.assert_pending(current, self.h.request)
        self.assert_provider(posts=1, lookups=0, settled=1)
        # Negative control only. The service cannot infer a shared business intent.
        other = {**self.h.request, **NEXT, "operation_id": "operation-B",
                 "idempotency_key": "idempotency-B"}
        self.assertEqual(current.submit(other)["state"], "SETTLED")
        self.assertEqual(current.reconcile(self.h.request)["receipt_bytes"], original)
        self.assertEqual(current.snapshot()["claims"], 2)
        self.assert_provider(posts=2, lookups=1, settled=2)

"""Check the destination constraints separately from conclusions drawn from exports."""
import sqlite3
import unittest
from contextlib import closing
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from recovery_review import CLOSE, OPEN, Finding, assess, create_destination, lookup, publish, trials
from retry_review import FIRST, RETRY


class DestinationTests(unittest.TestCase):
    def test_unique_per_edit_even_with_a_different_attempt(self):
        with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
            create_destination(db)
            publish(db, FIRST, OPEN)
            original = lookup(db)
            with self.assertRaises(sqlite3.IntegrityError):
                publish(db, RETRY, CLOSE - 1)
            self.assertEqual(lookup(db), original)
            self.assertEqual(db.total_changes, 1)

    def test_window_includes_open_and_excludes_close(self):
        for tick in (OPEN - 1, CLOSE, CLOSE + 1):
            with self.subTest(tick=tick), closing(sqlite3.connect(":memory:")) as db:
                create_destination(db)
                with self.assertRaises(sqlite3.IntegrityError):
                    publish(db, FIRST, tick)
                with self.assertRaises(LookupError):
                    lookup(db)

    def test_repeated_read_only_lookup_recovers_the_original_id(self):
        with TemporaryDirectory() as folder:
            path = Path(folder).resolve() / "page.sqlite"
            with closing(sqlite3.connect(path, isolation_level=None)) as writer:
                create_destination(writer)
                publish(writer, FIRST, CLOSE - 1)
                expected = lookup(writer)
            with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
                self.assertEqual(lookup(reader), expected)
                self.assertEqual(lookup(reader), expected)
                self.assertEqual(reader.total_changes, 0)
                with self.assertRaises(sqlite3.OperationalError):
                    reader.execute("DELETE FROM revisions")


class RecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = trials()

    def test_identical_confirmations_can_describe_different_commit_times(self):
        early, late = self.w["W1"], self.w["W2"]
        self.assertEqual(replace(early, history=None), replace(late, history=None))
        self.assertEqual(assess(early), Finding("matched", 1, (), True))
        self.assertEqual(assess(late), Finding("matched", 1, (1,), True))
        self.assertEqual(assess(replace(early, received_at=49)), Finding("matched", 1, (), False))

    def test_one_matching_reply_can_hide_a_second_commit(self):
        two = self.w["W3"]
        self.assertEqual(two.confirmation, self.w["W1"].confirmation)
        self.assertEqual(assess(two), Finding("matched", 2, (), True))
        first, second = two.history
        changed = replace(two, history=(first, replace(second, committed_at=CLOSE)))
        self.assertEqual(assess(changed), Finding("matched", 2, (2,), True))

    def test_unavailable_history_and_an_observed_empty_history_differ(self):
        missing = self.w["W4"]
        for name in ("W1", "W2", "W3"):
            self.assertEqual(replace(self.w[name], history=None), missing)
        self.assertEqual(assess(missing), Finding("unknown", None, None, True))
        self.assertEqual(assess(replace(missing, history=())), Finding("conflict", 0, (), True))

    def test_bad_confirmation_preserves_separate_history_findings(self):
        sample = self.w["W1"]
        expected = Finding("conflict", 1, (), True)
        self.assertEqual(assess(self.w["W5"]), expected)
        for field in ("attempt", "request", "page", "text_hash"):
            with self.subTest(field=field):
                wrong = replace(sample.confirmation, **{field: "unrelated"})
                self.assertEqual(assess(replace(sample, confirmation=wrong)), expected)
        second = self.w["W3"].history[1].ref
        self.assertEqual(assess(replace(self.w["W3"], confirmation=second)).link, "conflict")

    def test_incoherent_history_cannot_supply_a_count(self):
        sample = self.w["W1"]
        row, = sample.history
        for records in ((row, row), (replace(row, committed_at=sample.received_at + 1),),
                        (replace(row, ref=replace(row.ref, request="different")),)):
            with self.subTest(records=records):
                self.assertEqual(assess(replace(sample, history=records)), Finding("conflict", None, None, True))


if __name__ == "__main__":
    unittest.main()

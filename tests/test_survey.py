import csv
import io
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from count_votes import count


class TestSurvey(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.key = Path(tmp.name) / "key.csv"
        self.zip = Path(tmp.name) / "answers.zip"
        self.ids = [f"Q{i:02}" for i in range(1, 11)]
        with self.key.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["question", "A", "B", "C"])
            for i, q in enumerate(self.ids):
                labels = ["telea", "lama", "migan"]
                w.writerow([q, *labels[i % 3:], *labels[:i % 3]])

    def export(self, ids, choices):
        text = io.StringIO()
        w = csv.writer(text)
        w.writerow(["Stempel waktu", *(q + "_versi mana?" for q in ids)])
        w.writerow(["-", *choices])
        with ZipFile(self.zip, "w") as z:
            z.writestr("Jawaban.csv", text.getvalue().encode("utf-8-sig"))

    def test_question_order_and_rotating_labels(self):
        self.export(self.ids[::-1], [" b "] + ["A"] * 9)
        n, votes = count(self.zip, self.key)
        self.assertEqual(n, 1)
        self.assertEqual(votes["Q01"], {"telea": 1})
        self.assertEqual(votes["Q02"], {"lama": 1})
        self.assertEqual(votes["Q10"], {"lama": 1})
        self.assertEqual(sum(sum(c.values()) for c in votes.values()), 10)

    def test_reject_ambiguous_or_incomplete(self):
        self.export(self.ids + ["Q01"], ["A"] * 11)
        with self.assertRaisesRegex(ValueError, "ganda Q01"):
            count(self.zip, self.key)
        self.export(self.ids, ["A"] * 9 + [""])
        with self.assertRaisesRegex(ValueError, "Q10 kosong"):
            count(self.zip, self.key)

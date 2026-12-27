import json
import unittest

from offline_ai.answers import validate
from offline_ai.eligibility import exam_attendance


class EvidenceTests(unittest.TestCase):
    def test_citation_uses_source_page_and_verifies_exact_quote(self):
        hits = [(12, 7, "Minimum attendance is 75% for the semester.")]
        for quote, expected in (
            ("Minimum attendance is 75%", "answered"),
            ("Minimum attendance is 65%", "unsupported"),
        ):
            with self.subTest(quote=quote):
                output = validate(json.dumps({
                    "answer": quote,
                    "evidence": [{"id": 12, "quote": quote}],
                }), hits)
                self.assertEqual(output["status"], expected)
                if expected == "answered":
                    self.assertEqual(output["evidence"][0]["page"], 7)

    def test_unretrieved_passage_cannot_be_cited(self):
        self.assertEqual(validate(
            '{"answer":"English","evidence":[{"id":99,"quote":"The answer is English."}]}',
            [(7, 5, "The answer is English.")],
        )["status"], "unsupported")


class AttendanceTests(unittest.TestCase):
    def test_thresholds_and_condonation(self):
        for attendance, condonation, expected in (
            (None, "unknown", "unknown"),
            (64.99, "granted", "not_met"),
            (65, "unknown", "unknown"),
            (65, "granted", "conditional"),
            (74.99, "denied", "not_met"),
            (75, "unknown", "met"),
        ):
            with self.subTest(attendance=attendance, condonation=condonation):
                self.assertEqual(exam_attendance(attendance, condonation)["status"], expected)

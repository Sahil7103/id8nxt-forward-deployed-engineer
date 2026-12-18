import unittest
from pathlib import Path
from src.processor import process_dataset, extract_ticket

ROOT = Path(__file__).resolve().parents[1]

class ProcessorTests(unittest.TestCase):
    def test_all_24_messages_processed_and_ids_unique(self):
        results = process_dataset(ROOT / "data/sample_inbox.json")
        self.assertEqual(len(results), 24)
        self.assertEqual(len({r["id"] for r in results}), 24)

    def test_safety_and_sensitive_data_are_never_auto_sent(self):
        results = {r["id"]: r for r in process_dataset(ROOT / "data/sample_inbox.json")}
        self.assertEqual(results["m11"]["review_status"], "urgent_human_review")
        self.assertEqual(results["m08"]["review_status"], "human_review")
        self.assertNotRegex(results["m08"]["redacted_customer_message"], r"\b\d{4}\s\d{4}\s\d{4}\b")

    def test_ambiguous_ticket_is_not_fuzzy_matched(self):
        self.assertIsNone(extract_ticket("SR-4011 status please"))
        results = {r["id"]: r for r in process_dataset(ROOT / "data/sample_inbox.json")}
        self.assertIsNone(results["m14"]["ticket_id"])
        self.assertEqual(results["m14"]["review_status"], "human_review")

if __name__ == "__main__":
    unittest.main()

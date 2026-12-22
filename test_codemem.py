import unittest
from codemem import Memory

class Tests(unittest.TestCase):
    def setUp(self):
        self.m = Memory(".", ":memory:")

    def test_secret_redacted(self):
        self.m.add({"kind": "fact", "text": "api_key=abc123 used for payments"})
        self.assertNotIn("abc123", self.m.context("payments"))

    def test_duplicate_and_noise_ignored(self):
        e = {"id": "1", "kind": "bug", "text": "null user crashes"}
        self.assertIsNotNone(self.m.add(e))
        self.assertIsNone(self.m.add(e))
        self.assertIsNone(self.m.add({"kind": "chat", "text": "hello"}))

    def test_supersede(self):
        for db in ("MongoDB", "Postgres"):
            self.m.add({"kind": "decision", "topic": "db", "text": f"db is {db}"})
        self.assertEqual([r["text"] for r in self.m.search("db")], ["db is Postgres"])

if __name__ == "__main__":
    unittest.main()

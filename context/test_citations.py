import unittest
from citations import audit, controls, prompts, score


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.valid = dict(id="q3-1", document="B", page=2, amount=150, quoted_usd=150, currency="USD")

    def test_all_orders(self):
        rows = list(prompts())
        self.assertEqual(len({p["id"] for p in rows}), 24)
        for q in range(4):
            group = rows[q*6:q*6+6]
            self.assertEqual(len({tuple(d["document"] for d in p["documents"]) for p in group}), 6)
            self.assertEqual(len({p["question"] for p in group}), 1)

    def test_boundary(self):
        for i, match in enumerate([False, True, True, False], 1):
            self.assertEqual(score(dict(self.valid, id=f"q{i}-1"))["accepted"], match)

    def test_failure_modes(self):
        for key, value in [("document", "C"), ("page", 8), ("currency", "EUR"),
                           ("quoted_usd", 120), ("amount", 120), ("page", "2")]:
            self.assertFalse(score(dict(self.valid, **{key:value}))["accepted"])
        self.assertFalse(score({"id":"q3-1"})["accepted"])

    def test_invalid_records(self):
        self.assertEqual(len(audit([self.valid])["missing"]), 23)
        with self.assertRaises(ValueError):
            audit([self.valid, self.valid])
        with self.assertRaises(ValueError):
            audit([{"id":"unknown"}])

    def test_negative_control(self):
        result = controls()["correct_amount_wrong_page"]
        self.assertEqual(result, dict(quote_matches_page=24, page_governs=0,
                                      amount_and_currency=24, accepted=0))

if __name__ == "__main__":
    unittest.main()

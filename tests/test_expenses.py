
import unittest
from main import expenses, THRESHOLD, VALID_CATEGORIES


class TestExpenseTracker(unittest.TestCase):

    def setUp(self):
        expenses.clear()
        expenses.extend([
            {"category": "Food", "amount": 150.0, "date": "03-12-2026"},
            {"category": "Transport", "amount": 80.0, "date": "03-12-2026"}
        ])

    def test_total_expenses(self):
        total = sum(item["amount"] for item in expenses)
        self.assertEqual(total, 230.0)

    def test_average_expenses(self):
        average = sum(item["amount"] for item in expenses) / len(expenses)
        self.assertEqual(average, 115.0)

    def test_valid_categories(self):
        self.assertIn("Food", VALID_CATEGORIES)
        self.assertIn("Transport", VALID_CATEGORIES)

    def test_threshold(self):
        total = sum(item["amount"] for item in expenses)
        self.assertLess(total, THRESHOLD)

    def test_expense_count(self):
        self.assertEqual(len(expenses), 2)


if __name__ == "__main__":
    unittest.main()

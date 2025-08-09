import unittest
from datetime import datetime
from expense_tracker import (
    add_expense,
    delete_expense,
    monthly_report,
    view_expenses,
)

class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.expenses = [
            {"date": "2025-08-01", "category": "food", "amount": 150.0, "note": "lunch"},
            {"date": "2025-08-02", "category": "travel", "amount": 300.0, "note": "bus ticket"},
            {"date": "2025-08-03", "category": "shopping", "amount": 500.0, "note": "clothes"},
            {"date": "2025-08-04", "category": "food", "amount": 100.0, "note": "snacks"},
            {"date": "2025-08-05", "category": "entertainment", "amount": 200.0, "note": "movie"},
        ]
    def test_add_expense_valid(self):
        add_expense(self.expenses, "2025-08-06", "health", 75.0, "doctor visit")
        self.assertEqual(len(self.expenses), 6)
        self.assertEqual(self.expenses[-1]["category"], "health")
        self.assertEqual(self.expenses[-1]["amount"], 75.0)
        
    def test_add_expense_invalid_date(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, "08-06-2025", "health", 75.0)
            
    def test_add_expense_invalid_amount(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, "2025-08-06", "health", -10)
            
    def test_view_expenses_sort_none(self):
        result = view_expenses(self.expenses)
        self.assertEqual(len(result), 5)
        
    def test_view_expenses_sort_amount(self):
        result = view_expenses(self.expenses, sort_by="amount")
        amounts = [exp["amount"] for exp in result]
        self.assertEqual(amounts, sorted(amounts))

    def test_view_expenses_sort_date(self):
        result = view_expenses(self.expenses, sort_by="date")
        dates = [datetime.strptime(exp["date"], "%Y-%m-%d") for exp in result]
        self.assertEqual(dates, sorted(dates))

    def test_delete_expense_valid(self):
        deleted, new_expenses = delete_expense(self.expenses, 1)
        self.assertEqual(deleted["category"], "travel")
        self.assertEqual(len(new_expenses), 4)

    def test_delete_expense_invalid_index(self):
        with self.assertRaises(IndexError):
            delete_expense(self.expenses, 10)

    def test_monthly_report_existing_month(self):
        report = monthly_report(self.expenses, "2025-08")
        self.assertIsNotNone(report)

    def test_monthly_report_no_data(self):
        report = monthly_report(self.expenses, "2025-07")
        self.assertIsNone(report)

if __name__ == "__main__":
    unittest.main()
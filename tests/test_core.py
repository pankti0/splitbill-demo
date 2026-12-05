import unittest

from splitbill.core import (
    apply_discount,
    bill_summary,
    calculate_tip,
    format_money,
    split_evenly,
)


class TestTip(unittest.TestCase):
    def test_fifteen_percent_tip(self):
        # Issue #1: tip is wildly wrong
        self.assertEqual(calculate_tip(80, 15), 12.00)

    def test_zero_tip(self):
        self.assertEqual(calculate_tip(50, 0), 0)


class TestSplit(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_evenly(100, 4), 25.00)

    def test_zero_people_raises_clear_error(self):
        # Issue #2: should raise ValueError with a clear message, not ZeroDivisionError
        with self.assertRaises(ValueError):
            split_evenly(100, 0)


class TestDiscount(unittest.TestCase):
    def test_ten_percent_discount(self):
        self.assertEqual(apply_discount(100, 10), 90.00)


class TestFormat(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(format_money(12.5), "$12.50")

    def test_negative(self):
        # Issue #3: negative amounts should read -$5.00
        self.assertEqual(format_money(-5), "-$5.00")


class TestSummary(unittest.TestCase):
    def test_full_summary(self):
        s = bill_summary(80, 15, 4, 0)
        self.assertEqual(s["tip"], 12.00)
        self.assertEqual(s["total"], 92.00)
        self.assertEqual(s["per_person"], 23.00)

    def test_round_up(self):
        s = bill_summary(23.10, 0, 1, round_up=True)
        self.assertEqual(s["per_person"], 24.00)


if __name__ == "__main__":
    unittest.main()

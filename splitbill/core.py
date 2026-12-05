"""Core bill-splitting logic for SplitBill.

All money is handled in dollars as floats for simplicity.
"""

import math


def calculate_tip(subtotal, tip_percent):
    """Return the tip amount for a subtotal and a tip percentage (e.g. 15 for 15%)."""
    # BUG #1: tip_percent is treated as a fraction, not a percentage.
    return round(subtotal * tip_percent, 2)


def split_evenly(total, people, round_up=False):
    """Split a total evenly between a number of people. Returns the per-person amount."""
    # BUG #2: no guard against people == 0 (raises ZeroDivisionError).
    amount = round(total / people, 2)
    return float(math.ceil(amount)) if round_up else amount


def apply_discount(subtotal, discount_percent):
    """Apply a percentage discount (e.g. 10 for 10%) and return the new subtotal."""
    return round(subtotal * (1 - discount_percent / 100), 2)


def format_money(amount):
    """Format an amount as a dollar string, e.g. 12.5 -> '$12.50'."""
    # BUG #3: negative amounts render as '$-5.00' instead of '-$5.00'.
    return f"${amount:.2f}"


def bill_summary(subtotal, tip_percent, people, discount_percent=0, round_up=False):
    """Compute the full bill breakdown and return it as a dict."""
    discounted = apply_discount(subtotal, discount_percent)
    tip = calculate_tip(discounted, tip_percent)
    total = round(discounted + tip, 2)
    per_person = split_evenly(total, people, round_up=round_up)
    return {
        "subtotal": subtotal,
        "discounted_subtotal": discounted,
        "tip": tip,
        "total": total,
        "per_person": per_person,
    }

# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 2
# Question : 2.1 (helper module)
"""Helper functions for the retail billing system."""

GST_RATE = 0.18

# (minimum subtotal, discount rate) - checked from the highest tier down
DISCOUNT_TIERS = [(5000, 0.10), (2000, 0.07), (1000, 0.05), (0, 0.0)]


def money(amount):
    """Format a number as currency."""
    return f"Rs. {amount:,.2f}"


def get_discount_rate(subtotal):
    """Return the tiered discount rate for a subtotal."""
    for minimum, rate in DISCOUNT_TIERS:
        if subtotal >= minimum:
            return rate
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def line_total(price, qty):
    return price * qty


def read_positive_int(prompt):
    """Ask until the user enters a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if value <= 0:
            print("  Quantity must be at least 1.")
            continue
        return value

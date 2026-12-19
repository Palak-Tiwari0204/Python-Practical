# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 2
# Question : 2.1
"""Modular Retail Inventory & Billing System (uses billing_utils.py)."""
import math
import datetime

import billing_utils as bu

# code: {name, price, stock, category}
inventory = {
    "P101": {"name": "Basmati Rice 5kg", "price": 450.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Notebook (Pack of 5)", "price": 250.0, "stock": 30, "category": "Stationery"},
    "P103": {"name": "Wireless Mouse", "price": 799.0, "stock": 10, "category": "Electronics"},
    "P104": {"name": "Cooking Oil 1L", "price": 180.0, "stock": 40, "category": "Grocery"},
    "P105": {"name": "USB Pen Drive 64GB", "price": 650.0, "stock": 15, "category": "Electronics"},
    "P106": {"name": "Gel Pen Set", "price": 120.0, "stock": 50, "category": "Stationery"},
}

promo_items = {"P102", "P104", "P106"}          # items currently on promotion
promo_categories = {"Grocery", "Stationery"}   # categories currently on promotion

cart = []                                       # list of (code, qty)

print("========= STORE INVENTORY =========")
print(f"{'Code':<6}{'Item':<24}{'Price':>10}{'Stock':>7}  Category")
for code, item in inventory.items():
    print(f"{code:<6}{item['name']:<24}{item['price']:>10.2f}{item['stock']:>7}  {item['category']}")

print("\nAdd items to the cart. Type DONE when finished.")
while True:
    code = input("Item code: ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("  Unknown item code.")
        continue
    qty = bu.read_positive_int("  Quantity: ")
    if qty > inventory[code]["stock"]:
        print(f"  Only {inventory[code]['stock']} in stock.")
        continue
    inventory[code]["stock"] -= qty
    cart.append((code, qty))
    print(f"  Added {qty} x {inventory[code]['name']}")

if not cart:
    print("Cart is empty. Goodbye!")
    raise SystemExit

# ----- set operations -----
purchased_codes = {code for code, _ in cart}
purchased_categories = {inventory[code]["category"] for code in purchased_codes}

promo_bought = purchased_codes & promo_items          # intersection
promo_missed = promo_items - purchased_codes          # difference
cat_in_promo = purchased_categories & promo_categories
cat_not_in_promo = purchased_categories - promo_categories

# ----- billing -----
subtotal = 0.0
rows = []
for code, qty in cart:
    item = inventory[code]
    total = bu.line_total(item["price"], qty)
    subtotal += total
    rows.append((code, item["name"], qty, item["price"], total))

rate = bu.get_discount_rate(subtotal)
discount = subtotal * rate
taxable = subtotal - discount
gst = bu.calculate_gst(taxable)
grand = taxable + gst
payable = math.ceil(grand)                 # round up to next whole rupee
round_off = payable - grand

now = datetime.datetime.now()
print("\n" + "=" * 62)
print(f"{'INVOICE':^62}")
print(f"Date/Time: {now.strftime('%d-%b-%Y %H:%M:%S')}   Invoice No: INV{now.strftime('%Y%m%d%H%M%S')}")
print("=" * 62)
print(f"{'Code':<7}{'Item':<24}{'Qty':>4}{'Price':>12}{'Total':>14}")
print("-" * 62)
for code, name, qty, price, total in rows:
    print(f"{code:<7}{name:<24}{qty:>4}{price:>12.2f}{total:>14.2f}")
print("-" * 62)
print(f"{'Subtotal':<48}{bu.money(subtotal):>14}")
print(f"{f'Discount ({rate * 100:.0f}%)':<48}{'-' + bu.money(discount):>14}")
print(f"{f'GST ({bu.GST_RATE * 100:.0f}%)':<48}{bu.money(gst):>14}")
print(f"{'Round off':<48}{bu.money(round_off):>14}")
print("=" * 62)
print(f"{'AMOUNT PAYABLE':<48}{bu.money(payable):>14}")
print("=" * 62)

print("\nUnique categories purchased :", ", ".join(sorted(purchased_categories)))
print("Promotional categories bought:", ", ".join(sorted(cat_in_promo)) or "None")
print("Non-promotional categories   :", ", ".join(sorted(cat_not_in_promo)) or "None")
print("Promo items you bought       :", ", ".join(sorted(promo_bought)) or "None")
print("Promo items you missed       :", ", ".join(sorted(promo_missed)) or "None")

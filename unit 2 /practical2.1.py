
# Name: Ankita Mandal
# Roll No: 10218
# Unit: 2
# Question: 2.1
# Program: Billing Helper Module

import math


def calculate_discount(amount):
    if amount >= 2000:
        return amount * 0.10
    elif amount >= 1000:
        return amount * 0.05
    else:
        return 0


def calculate_gst(amount):
    return amount * 0.05


def calculate_total(amount):
    # Round total to 2 decimal places
    return math.floor(amount * 100 + 0.5) / 100


def print_invoice(cart, inventory, subtotal, discount, gst, total, purchased_categories):
    print("\n======================================")
    print("           RETAIL STORE INVOICE")
    print("======================================")

    for code, quantity in cart:
        item = inventory[code]
        price = item["price"]
        print(
            item["name"],
            "x", quantity,
            "=", calculate_total(price * quantity)
        )

    print("--------------------------------------")
    print("Subtotal       :", calculate_total(subtotal))
    print("Discount       :", calculate_total(discount))
    print("GST (5%)       :", calculate_total(gst))
    print("Final Amount   :", calculate_total(total))

    print("--------------------------------------")
    print("Purchased Categories:", purchased_categories)
    print("======================================")
    print("Thank you for shopping!")

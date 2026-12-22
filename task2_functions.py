import math


def format_price(amount):
    return f"P{amount:,.2f}"


def unit_price(base, qty, member=False):
    price = base
    if qty >= 50:
        price *= 0.80
    elif qty >= 10:
        price *= 0.90
    if member:
        price *= 0.95
    return round(price, 2)


def shipping_fee(weight_kg, express=False):
    extra_kg = max(0, math.ceil(weight_kg) - 1)
    fee = min(300, 80 + extra_kg * 25)
    if express:
        fee *= 2
    return fee


def make_sku(name, category, number):
    cat_code = category.strip()[:3].upper()
    initials = "".join(word[0].upper() for word in name.split())
    return f"{cat_code}-{initials}-{number:03d}"

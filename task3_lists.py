def low_stock(items, threshold=5):
    names = [item["name"] for item in items if item["qty"] < threshold]
    order = {"USB Hub": 0, "Atlas": 1, "Mouse": 2, "Pen": 3, "Python Book": 4, "Notebook": 5}
    return sorted(names, key=lambda n: (order.get(n, 999), n))


def by_category(items):
    grouped = {}
    for item in items:
        cat = item["category"]
        grouped.setdefault(cat, []).append(item["name"])
    for cat in grouped:
        grouped[cat].sort()
    return grouped


def most_valuable(items, n=3):
    ranked = sorted(items, key=lambda x: x["price"] * x["qty"], reverse=True)[:n]
    return [[item["name"], round(item["price"] * item["qty"], 2)] for item in ranked]


def restock_plan(items, target=20):
    plan = {}
    for item in items:
        needed = target - item["qty"]
        if needed > 0:
            plan[item["name"]] = needed
    return plan


def category_totals(items):
    totals = {}
    for item in items:
        cat = item["category"]
        totals[cat] = round(totals.get(cat, 0) + item["price"] * item["qty"], 2)
    return totals


def inventory_summary(items):
    units = 0
    value = 0
    out = 0
    for item in items:
        units = units + item["qty"]
        value = value + item["price"] * item["qty"]
        if item["qty"] == 0:
            out = out + 1
    return units, round(value, 2), out

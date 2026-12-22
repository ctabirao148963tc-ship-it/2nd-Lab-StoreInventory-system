def format_price(amount):
    return f"P{amount:,.2f}"


def main():
    stock = {}

    while True:
        try:
            line = input()
        except EOFError:
            break

        line = line.strip()
        if not line:
            continue

        parts = line.split()
        cmd = parts[0].upper()

        if cmd == "QUIT":
            print("Bye")
            break

        elif cmd == "ADD":
            if len(parts) < 5:
                print("Missing details")
                continue

            sku = parts[1].upper()
            qty_str = parts[2]
            price_str = parts[3]
            name = " ".join(parts[4:]).title()

            try:
                qty = int(qty_str)
                if qty < 0:
                    raise ValueError
            except ValueError:
                print("Invalid quantity")
                continue

            try:
                price = float(price_str)
                if price <= 0:
                    raise ValueError
            except ValueError:
                print("Invalid price")
                continue

            if sku in stock:
                print(f"SKU exists: {sku}")
                continue

            stock[sku] = {"name": name, "qty": qty, "price": price}
            print(f"Added: {name} ({sku}) x{qty} at {format_price(price)}")

        elif cmd == "SELL":
            if len(parts) < 3:
                print("Missing details")
                continue

            sku = parts[1].upper()
            try:
                qty = int(parts[2])
                if qty <= 0:
                    raise ValueError
            except ValueError:
                print("Invalid quantity")
                continue

            if sku not in stock:
                print(f"Unknown SKU: {sku}")
                continue

            if qty > stock[sku]["qty"]:
                print(f"Not enough stock: only {stock[sku]['qty']} left")
                continue

            stock[sku]["qty"] -= qty
            print(f"Sold: {qty} x {stock[sku]['name']}. Left: {stock[sku]['qty']}")

        elif cmd == "RESTOCK":
            if len(parts) < 3:
                print("Missing details")
                continue

            sku = parts[1].upper()
            try:
                qty = int(parts[2])
                if qty <= 0:
                    raise ValueError
            except ValueError:
                print("Invalid quantity")
                continue

            if sku not in stock:
                print(f"Unknown SKU: {sku}")
                continue

            stock[sku]["qty"] += qty
            print(f"Restocked: {stock[sku]['name']} now {stock[sku]['qty']}")

        elif cmd == "REPORT":
            if not stock:
                print("No items")
                continue

            total_value = 0.0
            for sku in sorted(stock.keys()):
                item = stock[sku]
                print(f"{sku} | {item['name']} | {item['qty']} | {format_price(item['price'])}")
                total_value += item["price"] * item["qty"]
            print(f"Total value: {format_price(total_value)}")

        else:
            print(f"Unknown command: {cmd}")


if __name__ == "__main__":
    main()

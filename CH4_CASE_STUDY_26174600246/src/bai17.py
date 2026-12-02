def calculate_cart(raw_items):
    cart = {}
    for item in raw_items.split(","):
        parts = item.split(":")
        if len(parts) == 3:
            code = parts[0].strip()
            price = int(parts[1].strip())
            qty = int(parts[2].strip())
            cart[code] = (price, qty)
    
    num_types = len(cart)
    total_qty = sum(qty for _, qty in cart.values())
    total_money = sum(price * qty for price, qty in cart.values())
    return num_types, total_qty, total_money

raw = input()
n, m, v = calculate_cart(raw)
print(f"SO LOAI: {n} | TONG MON: {m} | TONG TIEN: {v}")
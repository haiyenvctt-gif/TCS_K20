def process_sale(raw_stock, item_code, sell_qty):
    stock = {}
    for pair in raw_stock.split(","):
        if ":" in pair:
            code, qty = pair.split(":", 1)
            stock[code.strip().upper()] = int(qty.strip())
    
    code_key = item_code.strip().upper()
    if code_key not in stock:
        return "KHONG CO MA"
    if sell_qty > stock[code_key]:
        return "KHONG DU HANG"
    
    stock[code_key] -= sell_qty
    return f"MA: {code_key} | CON LAI: {stock[code_key]}"

raw_data = input()
code = input()
qty = int(input().strip())

print(process_sale(raw_data, code, qty))
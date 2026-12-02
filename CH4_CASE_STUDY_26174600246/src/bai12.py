def summarize_quantities(quantities):
    total = sum(quantities)
    in_stock = sum(1 for q in quantities if q > 0)
    max_q = max(quantities)
    return total, in_stock, max_q

raw = input()
quantities = [int(x.strip()) for x in raw.split(",")]

tong, loai_co_hang, max_val = summarize_quantities(quantities)
print(f"TONG: {tong} | LOAI CO HANG: {loai_co_hang} | MAX: {max_val}")
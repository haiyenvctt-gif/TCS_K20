def filter_scholarship(scores):
    return [s for s in scores if s >= 8.0]

raw = input()
scores = [float(x.strip()) for x in raw.split(",")]
eligible = filter_scholarship(scores)

if len(eligible) == 0:
    print("KHONG CO")
else:
    print(f"SO DIEM: {len(eligible)}")
    formatted = ",".join(f"{s:.1f}" for s in eligible)
    print(f"DIEM: {formatted}")
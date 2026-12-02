def is_eligible(score):
    return score >= 8.0

raw = input()
students = []
for pair in raw.split(","):
    if ":" in pair:
        sv_id, val = pair.split(":", 1)
        students.append({"id": sv_id.strip(), "score": float(val.strip())})

eligible_ids = [sv["id"] for sv in students if is_eligible(sv["score"])]

if len(eligible_ids) == 0:
    print("KHONG CO")
else:
    print(f"SO SV: {len(eligible_ids)}")
    print(f"MA SV: {','.join(eligible_ids)}")
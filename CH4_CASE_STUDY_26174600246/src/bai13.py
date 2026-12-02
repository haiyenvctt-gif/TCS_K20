def lookup_score(raw_pairs, target_subject):
    scores_dict = {}
    for pair in raw_pairs.split(","):
        if ":" in pair:
            sub, val = pair.split(":", 1)
            scores_dict[sub.strip().lower()] = float(val.strip())
    return scores_dict.get(target_subject.strip().lower())

raw_data = input()
query = input()

score = lookup_score(raw_data, query)
if score is None:
    print("KHONG CO MON HOC")
else:
    print(f"DIEM: {score:.1f}")
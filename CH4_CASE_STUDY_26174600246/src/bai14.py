def update_subject_score(raw_pairs, target_sub, new_score):
    scores_dict = {}
    for pair in raw_pairs.split(","):
        if ":" in pair:
            sub, val = pair.split(":", 1)
            scores_dict[sub.strip().lower()] = float(val.strip())
    
    key = target_sub.strip().lower()
    if key in scores_dict:
        old_score = scores_dict[key]
        scores_dict[key] = new_score
        return old_score, new_score
    return None

raw_data = input()
subject = input()
new_val = float(input().strip())

res = update_subject_score(raw_data, subject, new_val)
if res is None:
    print("KHONG CO MON HOC")
else:
    print(f"DIEM CU: {res[0]:.1f} | DIEM MOI: {res[1]:.1f}")
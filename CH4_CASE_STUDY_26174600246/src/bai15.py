def analyze_subjects(subjects):
    max_sub = ""
    max_score = -1.0
    for sub, score in subjects.items():
        if score > max_score:
            max_score = score
            max_sub = sub
    avg_score = sum(subjects.values()) / len(subjects)
    return max_sub, max_score, avg_score

raw = input()
subjects = {}
for pair in raw.split(","):
    if ":" in pair:
        sub, val = pair.split(":", 1)
        subjects[sub.strip().lower()] = float(val.strip())

top_sub, top_score, avg = analyze_subjects(subjects)
print(f"MON CAO NHAT: {top_sub} | DIEM: {top_score:.2f}")
print(f"TB: {avg:.2f}")
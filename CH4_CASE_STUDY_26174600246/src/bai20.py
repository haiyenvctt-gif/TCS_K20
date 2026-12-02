def summarize(students):
    n = len(students)
    passed = sum(1 for sv in students if sv["score"] >= 5.0)
    avg = sum(sv["score"] for sv in students) / n
    return n, passed, avg

raw = input()
students = []
for pair in raw.split(","):
    if ":" in pair:
        sv_id, val = pair.split(":", 1)
        students.append({"id": sv_id.strip(), "score": float(val.strip())})

n, dat, tb = summarize(students)
print(f"SO SV: {n} | DAT: {dat} | TB: {tb:.2f}")
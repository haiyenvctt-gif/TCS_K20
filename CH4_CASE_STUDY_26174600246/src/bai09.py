def update_score(scores, index, new_val):
    if 0 <= index < len(scores):
        scores[index] = new_val
        return True
    return False

raw = input()
idx = int(input().strip())
new_score = int(input().strip())
scores = [int(x.strip()) for x in raw.split(",")]

if update_score(scores, idx, new_score):
    print(",".join(str(x) for x in scores))
else:
    print("VI TRI KHONG HOP LE")
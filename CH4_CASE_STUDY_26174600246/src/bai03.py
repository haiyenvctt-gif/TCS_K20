def analyze_scores(scores):
    n = len(scores)
    min_score = min(scores)
    max_score = max(scores)
    avg_score = sum(scores) / n
    return n, min_score, max_score, avg_score

raw = input()
scores = [float(x.strip()) for x in raw.split(",")]

n, min_s, max_s, avg_s = analyze_scores(scores)
print(f"N: {n} | MIN: {min_s:.2f} | MAX: {max_s:.2f} | TB: {avg_s:.2f}")
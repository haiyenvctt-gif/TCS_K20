def classify_scores(scores):
    passed = 0
    failed = 0
    for s in scores:
        if s >= 5:
            passed += 1
        else:
            failed += 1
    return passed, failed

raw = input()
scores = [float(x.strip()) for x in raw.split(",")]

dat, chua_dat = classify_scores(scores)
print(f"DAT: {dat} | CHUA DAT: {chua_dat}")
def sort_descending(scores):
    arr = scores[:]
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_idx]:
                max_idx = j
        arr[i], arr[max_idx] = arr[max_idx], arr[i]
    return arr

raw = input()
scores = [int(x.strip()) for x in raw.split(",")]
sorted_scores = sort_descending(scores)

print(",".join(str(x) for x in sorted_scores))
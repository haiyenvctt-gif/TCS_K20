def count_fruits(fruits):
    targets = ["apple", "banana", "orange", "mango"]
    result = {}
    for t in targets:
        result[t] = fruits.count(t)
    return result

raw = input()
fruits = [x.strip().lower() for x in raw.split(",")]
counts = count_fruits(fruits)

for fruit in ["apple", "banana", "orange", "mango"]:
    print(f"{fruit}: {counts[fruit]}")

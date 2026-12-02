def find_positions(numbers, target):
    first = -1
    last = -1
    for i in range(len(numbers)):
        if numbers[i] == target:
            if first == -1:
                first = i
            last = i
    return first, last

raw_nums = input()
target = int(input().strip())
numbers = [int(x.strip()) for x in raw_nums.split(",")]

dau, cuoi = find_positions(numbers, target)
if dau == -1:
    print("KHONG TIM THAY")
else:
    print(f"DAU: {dau} | CUOI: {cuoi}")
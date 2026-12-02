def merge_scores(group1, group2):
    return group1 + group2

raw1 = input()
raw2 = input()

g1 = [int(x.strip()) for x in raw1.split(",")]
g2 = [int(x.strip()) for x in raw2.split(",")]

merged = merge_scores(g1, g2)
print(f"SO LUONG: {len(merged)}")
print(f"DIEM: {','.join(str(x) for x in merged)}")
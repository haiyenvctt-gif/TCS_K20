def count_attendance(records):
    summary = {}
    for cls, count in records:
        key = cls.strip().upper()
        summary[key] = summary.get(key, 0) + count
    return summary

raw_data = input()
target_cls = input().strip().upper()

records = []
for pair in raw_data.split(","):
    if ":" in pair:
        cls, num = pair.split(":", 1)
        records.append((cls, int(num.strip())))

attendance_dict = count_attendance(records)
if target_cls in attendance_dict:
    print(f"CO MAT: {attendance_dict[target_cls]}")
else:
    print("KHONG CO LOP")
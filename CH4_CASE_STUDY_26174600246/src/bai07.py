def unique_names(raw_str):
    seen = set()
    result = []
    for item in raw_str.split(","):
        cleaned = item.strip()
        if cleaned != "":
            key = cleaned.lower()
            if key not in seen:
                seen.add(key)
                result.append(cleaned)
    return result

data = input()
names = unique_names(data)

if len(names) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO TEN: {len(names)}")
    print(f"TEN: {','.join(names)}")
def clean_keywords(raw_str):
    parts = raw_str.split(",")
    keywords = []
    for item in parts:
        cleaned = item.strip().lower()
        if cleaned != "":
            keywords.append(cleaned)
    return keywords

data = input()
result = clean_keywords(data)

if len(result) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO LUONG: {len(result)}")
    print(f"DANH SACH: {' | '.join(result)}")
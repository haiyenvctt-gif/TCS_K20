def normalize_student(raw_str):
    parts = raw_str.split(";")
    if len(parts) != 3:
        return "SAI CAU TRUC"
    
    cleaned = [item.strip().upper() for item in parts]
    return f"{cleaned[0]} | {cleaned[1]} | {cleaned[2]}"

data = input()
print(normalize_student(data))
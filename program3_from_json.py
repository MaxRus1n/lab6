import json

filename = "students.json"

with open(filename, "r", encoding="utf-8") as f:
    students = json.load(f)

print("Зчитані записи з файлу:")
for surname, data in students.items():
    name, patronymic, year = data
    print(f"{surname} {name} {patronymic}, {year} р.н.")
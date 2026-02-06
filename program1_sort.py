words = [
    "english phrase",
    "інформація",
    "android",
    "Windows",
    "Добрий день",
    "матриця",
    "актова зала",
    "біоресурси",
    "єдиний",
    "кава",
    "історія",
    "Їжак",
    "Європа"
]

ukrainian_letters = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

def sort_key(word: str):
    first_char = word[0]
    if first_char.lower() in ukrainian_letters:
        return (0, first_char.lower(), word.lower())
    else:
        return (1, first_char.lower(), word.lower())

print("Заданий список:")
print(words)

sorted_words = sorted(words, key=sort_key)

print("\nВідсортований список:")
print(sorted_words)
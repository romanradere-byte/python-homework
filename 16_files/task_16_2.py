# Задача 16.2. Копіювання з заміною.
# Прочитайте файл, замініть всі входження слова, збережіть у новий файл.
#
# input.txt:
# The old car was parked near the old house.
# The old man smiled at the old dog.

def replace_in_file(src, dst, old, new):
    with open(src) as f:
        text = f.read()
    with open(dst, "w") as f:
        f.write(text.replace(old, new))

replace_in_file("input.txt", "output.txt", "old", "new")

with open("output.txt") as f:
    print(f.read())

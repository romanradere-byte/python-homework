# Задача 9.2. Скрипт-як-модуль і скрипт-як-CLI.
# При імпорті — лише надає функцію count_words(text).
# При запуску python task_9_2.py file.txt — друкує кількість слів у файлі.

def count_words(text):
    return len(text.split())

if __name__ == "__main__":
    import sys
    with open(sys.argv[1]) as f:
        print(count_words(f.read()))

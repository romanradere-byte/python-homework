# Задача 18.3. Чому tuple корисний як ключ словника.
# Пояснення: ключі dict мають бути hashable — їх хеш не повинен змінюватися.
# tuple є immutable, тому хеш стабільний — можна використовувати як ключ.
# list є mutable — значення може змінитися, хеш теж, тому Python забороняє
# використовувати list як ключ і кидає TypeError: unhashable type.

coords = {(50.45, 30.52): "Kyiv", (49.84, 24.03): "Lviv"}
print(coords[(50.45, 30.52)])

try:
    bad = {[1, 2]: "fail"}
except TypeError as e:
    print(e)

print(hash((1, 2)))

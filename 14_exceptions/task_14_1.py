# Задача 14.1. Власна ієрархія винятків.
# Базовий клас AppError(Exception) і підкласи NotFound, InvalidInput.
# Кожен приймає code і details, повертає зрозумілий рядок при str().

class AppError(Exception):
    def __init__(self, code, details):
        self.code = code
        self.details = details
        super().__init__(str(self))

    def __str__(self):
        return f"{type(self).__name__}[{self.code}]: {self.details}"

class NotFound(AppError):
    pass

class InvalidInput(AppError):
    pass

try:
    raise NotFound(404, "user_id=42 not found")
except AppError as e:
    print(e)

try:
    raise InvalidInput(400, "age must be positive")
except AppError as e:
    print(e)

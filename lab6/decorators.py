
# Імпортуємо wraps із модуля functools
from functools import wraps


# Створюємо декоратор add_exclamation
# func — це функція, яку ми будемо декорувати
def add_exclamation(func):

    # Зберігаємо інформацію про початкову функцію
    @wraps(func)

    # Створюємо внутрішню функцію-обгортку
    # *args — довільна кількість позиційних аргументів
    # **kwargs — довільна кількість іменованих аргументів
    def wrapper(*args, **kwargs):

        # Викликаємо початкову функцію
        # та зберігаємо результат у змінній result
        result = func(*args, **kwargs)

        # Перевіряємо, чи результат має тип str
        if isinstance(result, str):

            # Перевіряємо, чи закінчується текст знаком оклику
            if not result.endswith('!'):

                # Якщо немає знака оклику, додаємо його
                result += '!'

        # Повертаємо результат роботи функції
        return result

    # Повертаємо функцію-обгортку
    return wrapper

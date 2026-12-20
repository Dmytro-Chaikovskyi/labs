
# Імпортуємо декоратор add_exclamation
# із модуля lab6.decorators
from lab6.decorators import add_exclamation


# Застосовуємо декоратор до функції format_message
@add_exclamation
def format_message(text: str) -> str:

    # Видаляємо зайві пробіли на початку та в кінці тексту
    return text.strip()


# Застосовуємо той самий декоратор до функції get_greeting
@add_exclamation
def get_greeting(name: str) -> str:

    # Створюємо привітання з використанням імені
    return f"Привіт, {name}"


# Перевіряємо, чи файл запущено безпосередньо
if __name__ == "__main__":

    # Викликаємо функцію format_message
    # Передаємо текст із зайвими пробілами
    msg1 = format_message("Лабораторна робота успішно виконана")

    # Виводимо перше повідомлення
    print(msg1)

    # Викликаємо format_message з текстом "Ура!"
    msg2 = format_message("Ура!")

    # Виводимо друге повідомлення
    print(msg2)

    # Викликаємо функцію get_greeting
    # Передаємо ім'я Дмитро
    msg3 = get_greeting("Дмитро")

    # Виводимо привітання
    print(msg3)

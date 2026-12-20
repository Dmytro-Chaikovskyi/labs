
# Імпортуємо Any для позначення будь-якого типу даних
from typing import Any


# Лямбда-функція для форматування ціни до двох знаків після коми
format_price = lambda amount: f"{amount:.2f}грн"


# Лямбда-функція, яка відбирає тільки товари,
# кількість яких на складі більша за 0
get_available_items = lambda catalog: {
    item_id: item
    for item_id, item in catalog.items()
    if item["stock"] > 0
}


# Лямбда-функція для обчислення загальної вартості кошика
# Ціна кожного товару множиться на його кількість,
# після чого всі значення додаються за допомогою sum()
calc_cart_total = lambda cart, catalog: sum(
    catalog[item_id]["price"] * qty
    for item_id, qty in cart.items()
)


# Словник із даними для входу адміністратора
ADMIN_CREDENTIALS = {
    "login": "admin",       # Логін адміністратора
    "password": "123",      # Пароль адміністратора
}


# Основний словник каталогу товарів
# str — тип ID товару
# dict[str, Any] — внутрішній словник із характеристиками товару
CATALOG: dict[str, dict[str, Any]] = {
    "1": {"name": "Механічна клавіатура", "price": 1850.0, "stock": 6},
    "2": {"name": "Ігрова миша", "price": 950.5, "stock": 10},
    "3": {"name": "Килимок XL", "price": 420.0, "stock": 15},
    "4": {"name": "USB-C кабель 2м", "price": 199.9, "stock": 4},
}


# Функція для відображення каталогу товарів
def show_catalog(catalog: dict[str, dict[str, Any]]) -> None:

    # Виводимо заголовок каталогу
    print("\n--- КАТАЛОГ ТОВАРІВ ---")

    # Отримуємо тільки товари, які є в наявності
    available = get_available_items(catalog)

    # Перевіряємо, чи є доступні товари
    if not available:
        print("Наразі немає товарів у наявності.")
        return  # Завершуємо функцію, якщо товарів немає

    # Перебираємо всі доступні товари
    for item_id, item in available.items():

        # Виводимо ID, назву, ціну та залишок товару
        print(f"[{item_id}] {item['name']} — {format_price(item['price'])} (в наявності: {item['stock']})")


# Функція для відображення кошика покупця
def show_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:

    # Виводимо заголовок кошика
    print("\n--- КОШИК ---")

    # Перевіряємо, чи кошик порожній
    if not cart:
        print("Кошик порожній.")
        return  # Завершуємо функцію

    # Перебираємо товари, які знаходяться в кошику
    for item_id, qty in cart.items():

        # Знаходимо інформацію про товар у каталозі за його ID
        item = catalog[item_id]

        # Обчислюємо вартість товару з урахуванням кількості
        line_total = item["price"] * qty

        # Виводимо назву, кількість та загальну ціну товару
        print(f"[{item_id}] {item['name']} x{qty} = {format_price(line_total)}")

    # Обчислюємо та виводимо загальну суму всіх товарів
    print(f"Разом до сплати: {format_price(calc_cart_total(cart, catalog))}")


# Функція для додавання товару до кошика
def add_to_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:

    # Спочатку показуємо каталог доступних товарів
    show_catalog(catalog)

    # Запитуємо ID товару в користувача
    # strip() видаляє зайві пробіли на початку та в кінці
    item_id = input("Введіть ID товару для додавання: ").strip()

    # Перевіряємо, чи існує товар із таким ID
    if item_id not in catalog:
        print("Товар з таким ID не знайдено.")
        return  # Завершуємо функцію

    # Запитуємо кількість товару та перетворюємо її на ціле число
    try:
        qty = int(input("Введіть кількість: ").strip())

    # Якщо введено не число, обробляємо помилку
    except ValueError:
        print("Кількість має бути цілим числом.")
        return

    # Перевіряємо, чи кількість більша за нуль
    if qty <= 0:
        print("Кількість повинна бути більшою за 0.")
        return

    # Дізнаємося, скільки одиниць цього товару вже є в кошику
    # Якщо товару немає, get() повертає 0
    current_in_cart = cart.get(item_id, 0)

    # Отримуємо кількість товару, яка є на складі
    available_stock = catalog[item_id]["stock"]

    # Перевіряємо, чи вистачить товару на складі
    if current_in_cart + qty > available_stock:
        print(f"Недостатньо товару на складі. Доступно ще: {available_stock - current_in_cart}")
        return

    # Додаємо товар до кошика або збільшуємо його кількість
    cart[item_id] = current_in_cart + qty

    # Повідомляємо про успішне додавання товару
    print(f"Додано '{catalog[item_id]['name']}' ({qty} шт.) у кошик.")


# Функція для видалення товару або зменшення його кількості в кошику
def remove_from_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:

    # Перевіряємо, чи є товари в кошику
    if not cart:
        print("Кошик порожній, видаляти нічого.")
        return

    # Показуємо поточний вміст кошика
    show_cart(cart, catalog)

    # Запитуємо ID товару, який потрібно видалити
    item_id = input("Введіть ID товару для видалення: ").strip()

    # Перевіряємо, чи є цей товар у кошику
    if item_id not in cart:
        print("Цього товару немає у кошику.")
        return

    # Запитуємо кількість товару для видалення
    try:
        qty = int(input("Скільки одиниць видалити (0 — видалити повністю): ").strip())

    # Обробляємо помилку, якщо введено не ціле число
    except ValueError:
        print("Введіть коректне ціле число.")
        return

    # Якщо введено 0 або кількість не менша за кількість у кошику,
    # видаляємо товар повністю
    if qty <= 0 or qty >= cart[item_id]:

        # Зберігаємо назву товару перед видаленням
        removed_name = catalog[item_id]["name"]

        # Видаляємо товар зі словника кошика
        del cart[item_id]

        # Повідомляємо про повне видалення товару
        print(f"Товар '{removed_name}' повністю видалено з кошика.")

    else:
        # Зменшуємо кількість товару в кошику
        cart[item_id] -= qty

        # Повідомляємо про зміну кількості
        print(f"Кількість товару '{catalog[item_id]['name']}' зменшено на {qty}.")


# Функція для оформлення покупки
def buy_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:

    # Перевіряємо, чи є товари в кошику
    if not cart:
        print("Кошик порожній. Додайте товари перед покупкою.")
        return

    # Перевіряємо наявність кожного товару перед покупкою
    for item_id, qty in cart.items():

        # Якщо товару на складі менше, ніж потрібно,
        # покупка не оформлюється
        if catalog[item_id]["stock"] < qty:
            print(f"Помилка: для '{catalog[item_id]['name']}' не вистачає залишку на складі.")
            return

    # Обчислюємо загальну суму покупки
    total = calc_cart_total(cart, catalog)

    # Зменшуємо залишки товарів на складі після покупки
    for item_id, qty in cart.items():
        catalog[item_id]["stock"] -= qty

    # Очищаємо кошик після успішної покупки
    cart.clear()

    # Повідомляємо користувача про успішне оформлення покупки
    print(f"Покупку успішно оформлено! Сума оплати: {format_price(total)}")


# Функція для входу адміністратора та перегляду залишків
def admin_panel(catalog: dict[str, dict[str, Any]]) -> None:

    # Запитуємо логін адміністратора
    login = input("Логін адміністратора: ").strip()

    # Запитуємо пароль адміністратора
    password = input("Пароль адміністратора: ").strip()

    # Перевіряємо правильність логіна та пароля
    # != означає "не дорівнює", or означає "або"
    if login != ADMIN_CREDENTIALS["login"] or password != ADMIN_CREDENTIALS["password"]:
        print("Доступ заборонено: невірний логін або пароль.")
        return

    # Виводимо заголовок адміністративної панелі
    print("\n--- ЗАЛИШКИ НА СКЛАДІ (АДМІНІСТРАТОР) ---")

    # Перебираємо всі товари каталогу
    for item_id, item in catalog.items():

        # Виводимо інформацію про кожен товар та його залишок
        print(f"[{item_id}] {item['name']} | Ціна: {format_price(item['price'])} | Залишок: {item['stock']} шт.")


# Функція для відображення головного меню програми
def print_menu() -> None:

    # Виводимо назву магазину
    print("\n=== МІНІ-МАГАЗИН (ЛАБА 3) ===")

    # Пункти меню та відповідні команди
    print("1. Переглянути каталог товарів")
    print("2. Додати товар у кошик")
    print("3. Видалити товар з кошика")
    print("4. Переглянути кошик")
    print("5. Купити товари з кошика")
    print("6. Увійти як адміністратор (залишки)")
    print("0. Вихід")


# Головна функція, яка керує роботою всієї програми
def main() -> None:

    # Створюємо порожній словник для зберігання кошика покупця
    cart: dict[str, int] = {}

    # Запускаємо нескінченний цикл головного меню
    while True:

        # Виводимо меню на екран
        print_menu()

        # Отримуємо вибір користувача
        choice = input("Оберіть дію: ").strip()

        # Якщо введено 1, показуємо каталог
        if choice == "1":
            show_catalog(CATALOG)

        # Якщо введено 2, додаємо товар у кошик
        elif choice == "2":
            add_to_cart(cart, CATALOG)

        # Якщо введено 3, видаляємо товар із кошика
        elif choice == "3":
            remove_from_cart(cart, CATALOG)

        # Якщо введено 4, показуємо кошик
        elif choice == "4":
            show_cart(cart, CATALOG)

        # Якщо введено 5, оформлюємо покупку
        elif choice == "5":
            buy_cart(cart, CATALOG)

        # Якщо введено 6, відкриваємо панель адміністратора
        elif choice == "6":
            admin_panel(CATALOG)

        # Якщо введено 0, завершуємо програму
        elif choice == "0":
            print("Роботу завершено.")
            break  # Виходимо з циклу while

        # Якщо введено невідому команду
        else:
            print("Невідома команда. Спробуйте ще раз.")


# Перевіряємо, чи запущено цей файл безпосередньо
if __name__ == "__main__":

    # Запускаємо головну функцію програми
    main()

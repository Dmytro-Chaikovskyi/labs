from typing import Any

# Форматування ціни у вигляді ххх.ххгрн за допомогою lambda-функції
format_price = lambda amount: f"{amount:.2f}грн"

# Фільтрація доступних товарів (залишок більше 0) за допомогою lambda-функції
get_available_items = lambda catalog: {
    item_id: item for item_id, item in catalog.items() if item["stock"] > 0
}

# Підрахунок загальної суми кошика за допомогою lambda-функції
calc_cart_total = lambda cart, catalog: sum(
    catalog[item_id]["price"] * qty for item_id, qty in cart.items()
)

ADMIN_CREDENTIALS = {
    "login": "admin",
    "password": "123",
}

CATALOG: dict[str, dict[str, Any]] = {
    "1": {"name": "Механічна клавіатура", "price": 1850.0, "stock": 6},
    "2": {"name": "Ігрова миша", "price": 950.5, "stock": 10},
    "3": {"name": "Килимок XL", "price": 420.0, "stock": 15},
    "4": {"name": "USB-C кабель 2м", "price": 199.9, "stock": 4},
}


def show_catalog(catalog: dict[str, dict[str, Any]]) -> None:
    """Виводить каталог товарів із цінами у форматі ххх.ххгрн."""
    print("\n--- КАТАЛОГ ТОВАРІВ ---")
    available = get_available_items(catalog)
    if not available:
        print("Наразі немає товарів у наявності.")
        return

    for item_id, item in available.items():
        print(f"[{item_id}] {item['name']} — {format_price(item['price'])} (в наявності: {item['stock']})")


def show_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:
    """Виводить поточний вміст кошика та загальну суму."""
    print("\n--- КОШИК ---")
    if not cart:
        print("Кошик порожній.")
        return

    for item_id, qty in cart.items():
        item = catalog[item_id]
        line_total = item["price"] * qty
        print(f"[{item_id}] {item['name']} x{qty} = {format_price(line_total)}")

    print(f"Разом до сплати: {format_price(calc_cart_total(cart, catalog))}")


def add_to_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:
    """Додає обраний товар у кошик з урахуванням наявного залишку."""
    show_catalog(catalog)
    item_id = input("Введіть ID товару для додавання: ").strip()
    if item_id not in catalog:
        print("Товар з таким ID не знайдено.")
        return

    try:
        qty = int(input("Введіть кількість: ").strip())
    except ValueError:
        print("Кількість має бути цілим числом.")
        return

    if qty <= 0:
        print("Кількість повинна бути більшою за 0.")
        return

    current_in_cart = cart.get(item_id, 0)
    available_stock = catalog[item_id]["stock"]

    if current_in_cart + qty > available_stock:
        print(f"Недостатньо товару на складі. Доступно ще: {available_stock - current_in_cart}")
        return

    cart[item_id] = current_in_cart + qty
    print(f"Додано '{catalog[item_id]['name']}' ({qty} шт.) у кошик.")


def remove_from_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:
    """Видаляє товар або зменшує його кількість у кошику."""
    if not cart:
        print("Кошик порожній, видаляти нічого.")
        return

    show_cart(cart, catalog)
    item_id = input("Введіть ID товару для видалення: ").strip()
    if item_id not in cart:
        print("Цього товару немає у кошику.")
        return

    try:
        qty = int(input("Скільки одиниць видалити (0 — видалити повністю): ").strip())
    except ValueError:
        print("Введіть коректне ціле число.")
        return

    if qty <= 0 or qty >= cart[item_id]:
        removed_name = catalog[item_id]["name"]
        del cart[item_id]
        print(f"Товар '{removed_name}' повністю видалено з кошика.")
    else:
        cart[item_id] -= qty
        print(f"Кількість товару '{catalog[item_id]['name']}' зменшено на {qty}.")


def buy_cart(cart: dict[str, int], catalog: dict[str, dict[str, Any]]) -> None:
    """Оформлює покупку та списує товари із залишків."""
    if not cart:
        print("Кошик порожній. Додайте товари перед покупкою.")
        return

    for item_id, qty in cart.items():
        if catalog[item_id]["stock"] < qty:
            print(f"Помилка: для '{catalog[item_id]['name']}' не вистачає залишку на складі.")
            return

    total = calc_cart_total(cart, catalog)
    for item_id, qty in cart.items():
        catalog[item_id]["stock"] -= qty

    cart.clear()
    print(f"Покупку успішно оформлено! Сума оплати: {format_price(total)}")


def admin_panel(catalog: dict[str, dict[str, Any]]) -> None:
    """Авторизує адміністратора та показує залишки всіх товарів."""
    login = input("Логін адміністратора: ").strip()
    password = input("Пароль адміністратора: ").strip()

    if login != ADMIN_CREDENTIALS["login"] or password != ADMIN_CREDENTIALS["password"]:
        print("Доступ заборонено: невірний логін або пароль.")
        return

    print("\n--- ЗАЛИШКИ НА СКЛАДІ (АДМІНІСТРАТОР) ---")
    for item_id, item in catalog.items():
        print(f"[{item_id}] {item['name']} | Ціна: {format_price(item['price'])} | Залишок: {item['stock']} шт.")


def print_menu() -> None:
    """Виводить головне меню магазину."""
    print("\n=== МІНІ-МАГАЗИН (ЛАБА 3) ===")
    print("1. Переглянути каталог товарів")
    print("2. Додати товар у кошик")
    print("3. Видалити товар з кошика")
    print("4. Переглянути кошик")
    print("5. Купити товари з кошика")
    print("6. Увійти як адміністратор (залишки)")
    print("0. Вихід")


def main() -> None:
    """Головна точка входу в програму."""
    cart: dict[str, int] = {}

    while True:
        print_menu()
        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            show_catalog(CATALOG)
        elif choice == "2":
            add_to_cart(cart, CATALOG)
        elif choice == "3":
            remove_from_cart(cart, CATALOG)
        elif choice == "4":
            show_cart(cart, CATALOG)
        elif choice == "5":
            buy_cart(cart, CATALOG)
        elif choice == "6":
            admin_panel(CATALOG)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невідома команда. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
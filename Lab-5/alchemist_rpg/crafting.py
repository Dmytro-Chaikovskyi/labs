import random
from config import DAILY_INGREDIENTS_COUNT
from utils import NotEnoughItemsException, get_valid_int


def give_daily_ingredients(ing_inv, ingredients_pool):
    try:
        print(f"\n[Ранок] Вам доставлено {DAILY_INGREDIENTS_COUNT} випадкових інгредієнтів:")
        chosen = random.sample(ingredients_pool, DAILY_INGREDIENTS_COUNT)
        for item in chosen:
            qty = random.randint(1, 3)
            print(f"  + {item} (x{qty})")
            ing_inv.add_item(item, qty)
    except Exception as e:
        print(f"[Помилка видачі щоденних інгредієнтів]: {e}")


def get_available_recipes(ing_inv, recipes):
    available = []
    try:
        for potion_name, data in recipes.items():
            can_craft = True
            for req_ing, req_qty in data["ingredients"].items():
                if ing_inv.get_total_count(req_ing) < req_qty:
                    can_craft = False
                    break
            if can_craft:
                available.append(potion_name)
    except Exception as e:
        print(f"[Помилка перевірки рецептів]: {e}")
    return available


def craft_menu(ing_inv, pot_inv, recipes):
    try:
        print("\n=== АЛХІМІЧНИЙ СТІЛ ===")
        print("1. Показати доступні для крафту зілля (на основі ваших інгредієнтів)")
        print("2. Показати всі 50 рецептів")
        print("0. Назад")

        choice = get_valid_int("Оберіть дію: ", 0, 2)
        if choice == 0:
            return

        if choice == 2:
            for idx, (name, data) in enumerate(recipes.items(), 1):
                reqs = ", ".join([f"{k} x{v}" for k, v in data["ingredients"].items()])
                print(f"{idx:02d}. {name} (Ціна: {data['price']} зол.) -> Потрібно: {reqs}")
            return

        available = get_available_recipes(ing_inv, recipes)
        if not available:
            print("[Алхімія]: У вас недостатньо інгредієнтів для жодного зілля.")
            return

        print("\nДоступні зілля для варіння:")
        for idx, name in enumerate(available, 1):
            data = recipes[name]
            reqs = ", ".join([f"{k} x{v}" for k, v in data["ingredients"].items()])
            print(f"{idx}. {name} (Ціна: {data['price']} зол.) | Рецепт: {reqs}")
        print("0. Скасувати")

        p_choice = get_valid_int("Оберіть номер зілля для створення: ", 0, len(available))
        if p_choice == 0:
            return

        selected_potion = available[p_choice - 1]
        recipe_data = recipes[selected_potion]

        if not pot_inv.add_item(selected_potion, 1):
            print("[Алхімія]: Звільніть місце в інвентарі зілля перед варінням!")
            return

        for req_ing, req_qty in recipe_data["ingredients"].items():
            if not ing_inv.remove_item(req_ing, req_qty):
                pot_inv.remove_item(selected_potion, 1)
                raise NotEnoughItemsException("Помилка списання ресурсів під час крафту.")

        print(f"[Успіх]: Ви успішно зварили '{selected_potion}'!")

    except NotEnoughItemsException as e:
        print(f"[Помилка крафту]: {e}")
    except Exception as e:
        print(f"[Непередбачувана помилка в меню крафту]: {e}")


def sell_potions_end_of_day(pot_inv, recipes, current_gold):
    try:
        print("\n=== ВЕЧІРНЯ ТОРГІВЛЯ ===")
        if not pot_inv.slots:
            print("У вас немає зілля на продаж.")
            return current_gold

        earned_total = 0
        for slot in list(pot_inv.slots):
            p_name = slot["item"]
            count = slot["count"]
            unit_price = recipes.get(p_name, {}).get("price", 10)

            print(f"\nУ вас є: {p_name} ({count} шт.) по {unit_price} золота за шт.")
            sell_qty = get_valid_int(f"Скільки штук продати? (0 - {count}): ", 0, count)

            if sell_qty > 0:
                if pot_inv.remove_item(p_name, sell_qty):
                    profit = sell_qty * unit_price
                    earned_total += profit
                    print(f"Продано {sell_qty} шт. '{p_name}' за {profit} золота.")

        print(f"\n[Підсумок торгівлі]: Зароблено за вечір: {earned_total} золота.")
        return current_gold + earned_total

    except Exception as e:
        print(f"[Помилка під час торгівлі]: {e}")
        return current_gold
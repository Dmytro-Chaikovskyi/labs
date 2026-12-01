from config import (
    MAX_POTION_SLOTS, MAX_POTION_STACK,
    MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK,
    TARGET_GOLD, MAX_DAYS, DAILY_TAX, STARTING_GOLD
)
from database import generate_game_data
from inventory import SlotInventory
from crafting import give_daily_ingredients, craft_menu, sell_potions_end_of_day
from utils import get_valid_int


def drop_item_menu(inventory):
    try:
        inventory.display()
        if not inventory.slots:
            return
        slot_num = get_valid_int("Оберіть номер слота для викидання предмета (0 - скасувати): ", 0, len(inventory.slots))
        if slot_num == 0:
            return
        target_slot = inventory.slots[slot_num - 1]
        qty = get_valid_int(f"Скільки штук '{target_slot['item']}' викинути? (1-{target_slot['count']}): ", 1, target_slot['count'])
        inventory.remove_item(target_slot['item'], qty)
        print("[Система]: Предмети викинуто.")
    except Exception as e:
        print(f"[Помилка при викиданні предмета]: {e}")


def check_game_over(day, gold):
    try:
        if gold >= TARGET_GOLD:
            print("\n" + "=" * 50)
            print("ПЕРЕМОГА! ВИ СТАЛИ ВЕЛИКИМ МАГІСТРОМ АЛХІМІЇ!")
            print(f"На {day}-й день ви накопичили {gold} золота (мета: {TARGET_GOLD})")
            print("і викупили Королівську Вежу Алхіміків у повну власність!")
            print("=" * 50)
            return True

        if gold < 0:
            print("\n" + "=" * 50)
            print("ПОРАЗКА! БАНКРУТСТВО!")
            print("Ви не змогли сплатити оренду лабораторії. Гільдія конфіскувала")
            print("ваші котли та вигнала вас із міста.")
            print("=" * 50)
            return True

        if day >= MAX_DAYS:
            print("\n" + "=" * 50)
            print("ПОРАЗКА! ЧАС ВИЙШОВ!")
            print(f"Минуло {MAX_DAYS} днів. Ви зібрали лише {gold}/{TARGET_GOLD} золота.")
            print("Королівський інспектор закрив вашу лавку через низьку прибутковість.")
            print("=" * 50)
            return True

        return False
    except Exception as e:
        print(f"[Помилка перевірки кінцівки гри]: {e}")
        return False


def run_game():
    try:
        print("=== СИМУЛЯТОР АЛХІМІКА ===")
        print(f"Мета гри: заробити {TARGET_GOLD} золота за {MAX_DAYS} днів.")
        print(f"Щодня в кінці дня списується оренда лабораторії: {DAILY_TAX} золота.")

        ingredients_pool, recipes = generate_game_data()
        if not ingredients_pool or not recipes:
            raise RuntimeError("Не вдалося ініціалізувати ігрові дані.")

        potion_inventory = SlotInventory("Інвентар зілля", MAX_POTION_SLOTS, MAX_POTION_STACK)
        ingredient_inventory = SlotInventory("Інвентар інгредієнтів", MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK)

        gold = STARTING_GOLD
        day = 1

        while True:
            print("\n" + "#" * 45)
            print(f"ДЕНЬ {day}/{MAX_DAYS} | БАЛАНС: {gold} / {TARGET_GOLD} золота")
            print("#" * 45)

            give_daily_ingredients(ingredient_inventory, ingredients_pool)

            day_active = True
            while day_active:
                try:
                    print("\n--- Денні дії ---")
                    print("1. Відкрити алхімічний стіл (Крафт зілля)")
                    print("2. Переглянути інвентар інгредієнтів")
                    print("3. Переглянути інвентар зілля")
                    print("4. Викинути зайві інгредієнти")
                    print("5. Викинути зайві зілля")
                    print("6. Завершити день (Перейти до продажу зілля)")
                    print("0. Вийти з гри")

                    action = get_valid_int("Ваш вибір: ", 0, 6)

                    if action == 1:
                        craft_menu(ingredient_inventory, potion_inventory, recipes)
                    elif action == 2:
                        ingredient_inventory.display()
                    elif action == 3:
                        potion_inventory.display()
                    elif action == 4:
                        drop_item_menu(ingredient_inventory)
                    elif action == 5:
                        drop_item_menu(potion_inventory)
                    elif action == 6:
                        day_active = False
                    elif action == 0:
                        print("Гру завершено достроково.")
                        return

                except Exception as e:
                    print(f"[Помилка в денному меню]: {e}")

            gold = sell_potions_end_of_day(potion_inventory, recipes, gold)

            print(f"\n[Кінець дня]: Сплата оренди лабораторії (-{DAILY_TAX} золота).")
            gold -= DAILY_TAX

            if check_game_over(day, gold):
                break

            day += 1

    except Exception as fatal_error:
        print(f"[КРИТИЧНИЙ ЗБІЙ ПРОГРАМИ]: {fatal_error}")


if __name__ == "__main__":
    run_game()
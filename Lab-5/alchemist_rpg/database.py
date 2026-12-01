import random


def generate_game_data():
    try:
        random.seed(42)

        prefixes = [
            "Сушений", "Свіжий", "Місячний", "Сонячний", "Отруйний", "Кривавий",
            "Примарний", "Вогняний", "Крижаний", "Гірський", "Болотний", "Темний",
            "Світлий", "Древній", "Гнилий", "Золотий", "Срібний", "Ефірний", "Дикий", "Кам'яний"
        ]
        bases = [
            "корінь мандрагори", "лист шавлії", "гриб-поганка", "пил феї", "кіготь гарпії",
            "луска дракона", "сльоза русалки", "ікло вовка", "цвіт папороті", "мох"
        ]
        ingredients_pool = []
        for p in prefixes:
            for b in bases:
                ingredients_pool.append(f"{p} {b}")

        potion_types = [
            "Зілля лікування", "Еліксир мани", "Настій сили", "Зілля невидимості",
            "Відвар швидкості", "Отрута василіска", "Еліксир мудрості", "Зілля вогнестійкості",
            "Зілля нічного бачення", "Еліксир левітації"
        ]
        potion_tiers = [
            "слабке", "звичайне", "концентроване", "велике", "майстерне"
        ]
        recipes = {}
        tier_multiplier = {"слабке": 1, "звичайне": 2, "концентроване": 3, "велике": 4, "майстерне": 5}

        for p_type in potion_types:
            for tier in potion_tiers:
                potion_name = f"{p_type} ({tier})"
                num_req = 2 if tier in ["слабке", "звичайне"] else 3
                chosen_ings = random.sample(ingredients_pool, num_req)

                req_dict = {}
                for ing in chosen_ings:
                    req_dict[ing] = random.randint(1, 2)

                base_price = 45 * tier_multiplier[tier] + random.randint(5, 25)
                recipes[potion_name] = {
                    "ingredients": req_dict,
                    "price": base_price
                }

        return ingredients_pool, recipes

    except Exception as e:
        print(f"[Критична помилка генерації бази даних]: {e}")
        return [], {}
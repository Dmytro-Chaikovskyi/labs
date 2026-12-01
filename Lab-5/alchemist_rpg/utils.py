class GameException(Exception):
    pass


class InventoryFullException(GameException):
    pass


class NotEnoughItemsException(GameException):
    pass


def get_valid_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            raw = input(prompt).strip()
            value = int(raw)
            if min_val is not None and value < min_val:
                raise ValueError(f"Число має бути не менше {min_val}.")
            if max_val is not None and value > max_val:
                raise ValueError(f"Число має бути не більше {max_val}.")
            return value
        except ValueError as e:
            print(f"[Помилка вводу]: {e}. Спробуйте ще раз.")
        except KeyboardInterrupt:
            print("\n[Система]: Вихід із гри перервано користувачем.")
            exit(0)
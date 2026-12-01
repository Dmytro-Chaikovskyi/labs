from utils import InventoryFullException, NotEnoughItemsException


class SlotInventory:
    def __init__(self, name, max_slots, max_stack):
        self.name = name
        self.max_slots = max_slots
        self.max_stack = max_stack
        self.slots = []

    def add_item(self, item_name, amount=1):
        try:
            if amount <= 0:
                raise ValueError("Кількість для додавання має бути більшою за 0.")

            remaining = amount

            for slot in self.slots:
                if slot["item"] == item_name and slot["count"] < self.max_stack:
                    space = self.max_stack - slot["count"]
                    to_add = min(space, remaining)
                    slot["count"] += to_add
                    remaining -= to_add
                    if remaining == 0:
                        return True

            while remaining > 0:
                if len(self.slots) >= self.max_slots:
                    raise InventoryFullException(
                        f"Інвентар '{self.name}' переповнений! Не вдалося покласти {remaining} шт. '{item_name}'."
                    )
                to_add = min(self.max_stack, remaining)
                self.slots.append({"item": item_name, "count": to_add})
                remaining -= to_add

            return True

        except InventoryFullException as e:
            print(f"[Увага]: {e}")
            return False
        except Exception as e:
            print(f"[Помилка інвентаря при додаванні]: {e}")
            return False

    def get_total_count(self, item_name):
        try:
            total = 0
            for slot in self.slots:
                if slot["item"] == item_name:
                    total += slot["count"]
            return total
        except Exception as e:
            print(f"[Помилка підрахунку предметів]: {e}")
            return 0

    def remove_item(self, item_name, amount=1):
        try:
            if amount <= 0:
                raise ValueError("Кількість для видалення має бути більшою за 0.")

            if self.get_total_count(item_name) < amount:
                raise NotEnoughItemsException(f"Недостатньо '{item_name}' (потрібно {amount}).")

            remaining = amount
            for i in range(len(self.slots) - 1, -1, -1):
                slot = self.slots[i]
                if slot["item"] == item_name:
                    if slot["count"] <= remaining:
                        remaining -= slot["count"]
                        self.slots.pop(i)
                    else:
                        slot["count"] -= remaining
                        remaining = 0
                    if remaining == 0:
                        break
            return True

        except NotEnoughItemsException as e:
            print(f"[Відмова]: {e}")
            return False
        except Exception as e:
            print(f"[Помилка інвентаря при видаленні]: {e}")
            return False

    def display(self):
        try:
            print(f"\n--- {self.name} (Зайнято слотів: {len(self.slots)}/{self.max_slots}) ---")
            if not self.slots:
                print("  [Порожньо]")
                return
            for idx, slot in enumerate(self.slots, 1):
                print(f"  Слот {idx:02d}: {slot['item']} [{slot['count']}/{self.max_stack}]")
        except Exception as e:
            print(f"[Помилка відображення інвентаря]: {e}")
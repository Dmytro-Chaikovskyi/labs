USERS: dict[str, dict[str, object]] = {
    "ivan_k": {
        "password": "123",
        "grades": [10, 4, 8, 12, 3, 7],
    },
    "olena_m": {
        "password": "456",
        "grades": [11, 9, 5, 6, 12],
    },
    "taras_p": {
        "password": "789",
        "grades": [2, 4, 5, 1, 8, 3],
    },
    "sofia_v": {
        "password": "000",
        "grades": [7, 10, 6, 9, 4, 11],
    },
}


def authenticate(login: str, password: str, users: dict[str, dict[str, object]]) -> dict[str, object] | None:
    account = users.get(login)
    if account is None or account["password"] != password:
        return None
    return account


def count_grades(grades: list[int]) -> tuple[int, int]:
    satisfactory = sum(1 for g in grades if 5 <= g <= 12)
    unsatisfactory = sum(1 for g in grades if 1 <= g <= 4)
    return satisfactory, unsatisfactory


def main() -> None:
    login = input("Введіть логін: ").strip()
    password = input("Введіть пароль: ").strip()

    account = authenticate(login, password, USERS)
    if account is None:
        print("Невірний логін або пароль.")
        return

    grades: list[int] = account["grades"]  # type: ignore[assignment]
    satisfactory, unsatisfactory = count_grades(grades)

    print(f"\nКористувач: {login}")
    print("Усі оцінки:", ", ".join(str(g) for g in grades))
    print(f"Кількість оцінок (5–12, задовільно): {satisfactory}")
    print(f"Кількість оцінок (1–4, незадовільно): {unsatisfactory}")


if __name__ == "__main__":
    main()
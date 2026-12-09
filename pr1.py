import math


def safe_int_input(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Ошибка: введите корректное целое число.")


def ask_continue():
    while True:
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()
        if answer in ("да", "yes", "y", "д"):
            return True
        if answer in ("нет", "no", "n", "н"):
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def is_prime(n):
    n = abs(n)
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_perfect_square(n):
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


def analyze_number(n):
    if n > 0:
        sign = "положительное"
    elif n < 0:
        sign = "отрицательное"
    else:
        sign = "ноль"

    parity = "чётное" if n % 2 == 0 else "нечётное"
    div3 = "да" if n % 3 == 0 else "нет"
    div5 = "да" if n % 5 == 0 else "нет"
    prime = "да" if is_prime(n) else "нет"
    digits = len(str(abs(n)))
    square = "да" if is_perfect_square(n) else "нет"

    print(f"\nВаше число: {n}")
    print(f"Знак: {sign}")
    print(f"Чётность: {parity}")
    print(f"Делится на 3: {div3}")
    print(f"Делится на 5: {div5}")
    print(f"Простое: {prime}")
    print(f"Количество цифр: {digits}")
    print(f"Полный квадрат: {square}")


def main():
    print("=== Проверка характеристик числа ===")
    while True:
        n = safe_int_input("Введите целое число: ")
        analyze_number(n)
        if not ask_continue():
            print("Работа программы завершена.")
            break


if __name__ == "__main__":
    main()
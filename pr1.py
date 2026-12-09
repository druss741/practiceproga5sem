import math
import argparse
import datetime


def log_error(error_type, error_msg, operation):
    """Записывает ошибку в файл errors.log"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("errors.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {error_type}:\n")
        f.write(f"{error_msg}\n")
        f.write(f"Message: Error while performing {operation}.\n\n")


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


def analyze_number(n, args):
    """Анализирует число в зависимости от переданных аргументов (--all, --prime и т.д.)"""
    print(f"Number: {n}")
    
    # Если пользователь не передал ни один флаг, делаем полный анализ по умолчанию
    if not (args.prime or args.even or args.square or args.all):
        args.all = True

    if args.all:
        sign = "Yes" if n > 0 else ("No" if n < 0 else "Zero")
        print(f"Positive: {sign}")
        print(f"Even: {'Yes' if n % 2 == 0 else 'No'}")
        print(f"Divisible by 3: {'Yes' if n % 3 == 0 else 'No'}")
        print(f"Divisible by 5: {'Yes' if n % 5 == 0 else 'No'}")
        print(f"Prime: {'Yes' if is_prime(n) else 'No'}")
        print(f"Perfect square: {'Yes' if is_perfect_square(n) else 'No'}")
        print(f"Number of digits: {len(str(abs(n)))}")
    else:
        if args.prime:
            print(f"Prime: {'Yes' if is_prime(n) else 'No'}")
        if args.even:
            print(f"Even: {'Yes' if n % 2 == 0 else 'No'}")
        if args.square:
            print(f"Perfect square: {'Yes' if is_perfect_square(n) else 'No'}")


def interactive_mode():
    """Старый режим работы через консоль (вопрос-ответ)"""
    print("=== Проверка характеристик числа (Интерактивный режим) ===")
    while True:
        n = safe_int_input("Введите целое число: ")
        # Создаем пустой объект args для интерактивного режима (всегда полный анализ)
        class DummyArgs:
            prime = False
            even = False
            square = False
            all = True
        analyze_number(n, DummyArgs())
        
        if not ask_continue():
            print("Работа программы завершена.")
            break


def main():
    parser = argparse.ArgumentParser(description="Программа для проверки характеристик числа")
    parser.add_argument("number", type=str, nargs="?", help="Число для анализа")
    parser.add_argument("--prime", action="store_true", help="Проверить, является ли число простым")
    parser.add_argument("--even", action="store_true", help="Проверить, является ли число чётным")
    parser.add_argument("--square", action="store_true", help="Проверить, является ли число полным квадратом")
    parser.add_argument("--all", action="store_true", help="Выполнить полный анализ числа")

    args = parser.parse_args()

    # Если число не передано в аргументах, запускаем старый режим
    if args.number is None:
        interactive_mode()
    else:
        # Режим работы через аргументы командной строки
        try:
            n = int(args.number)
            analyze_number(n, args)
        except ValueError as e:
            # Логируем ошибку
            log_error("ValueError", "Invalid input value.", "converting input to int")
            print("Ошибка: введено не целое число. Подробности в errors.log")
        except Exception as e:
            # Логируем любые другие ошибки
            log_error(type(e).__name__, str(e), "analyzing number")
            print("Произошла непредвиденная ошибка. Подробности в errors.log")


if __name__ == "__main__":
    main()
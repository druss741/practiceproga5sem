import math  # Импорт математики для корней
import argparse  # Импорт для аргументов командной строки
import datetime  # Импорт для даты и времени в логах


def log_error(error_type, error_msg, operation):
    # Записывает ошибку в файл errors.log
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Текущее время
    with open("errors.log", "a", encoding="utf-8") as f:  # Открываем файл в режиме добавления
        f.write(f"[{timestamp}] {error_type}:\n")  # Пишем дату и тип ошибки
        f.write(f"{error_msg}\n")  # Пишем текст ошибки
        f.write(f"Message: Error while performing {operation}.\n\n")  # Пишем где произошла ошибка


def safe_int_input(prompt):
    # Безопасный ввод числа с защитой от букв
    while True:
        raw = input(prompt).strip()  # Читаем ввод и убираем пробелы
        try:
            return int(raw)  # Пытаемся превратить в число
        except ValueError:
            print("Ошибка: введите корректное целое число.")  # Если ввели буквы


def ask_continue():
    # Спрашивает хочет ли пользователь продолжить
    while True:
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()  # Читаем ответ и делаем маленькими буквами
        if answer in ("да", "yes", "y", "д"):  # Варианты согласия
            return True
        if answer in ("нет", "no", "n", "н"):  # Варианты отказа
            return False
        print("Ошибка: введите 'да' или 'нет'.")  # Если ввели что-то другое


def is_prime(n):
    # Проверяет является ли число простым
    n = abs(n)  # Берем модуль числа
    if n < 2:
        return False  # Числа меньше 2 не простые
    if n in (2, 3):
        return True  # 2 и 3 простые
    if n % 2 == 0:
        return False  # Четные числа больше 2 не простые
    for i in range(3, int(math.isqrt(n)) + 1, 2):  # Проверяем нечетные делители
        if n % i == 0:
            return False  # Нашли делитель значит не простое
    return True  # Делителей нет значит простое


def is_perfect_square(n):
    # Проверяет является ли число полным квадратом
    if n < 0:
        return False  # Отрицательные не могут быть квадратом
    root = math.isqrt(n)  # Берем целый корень
    return root * root == n  # Проверяем точный ли корень


def analyze_number(n, args):
    # Анализирует число в зависимости от флагов
    print(f"Number: {n}")  # Выводим само число
    
    # Если не передан ни один флаг делаем полный анализ по умолчанию
    if not (args.prime or args.even or args.square or args.all):
        args.all = True

    if args.all:
        # Полный анализ числа
        sign = "Yes" if n > 0 else ("No" if n < 0 else "Zero")  # Знак числа
        print(f"Positive: {sign}")  # Положительное или нет
        print(f"Even: {'Yes' if n % 2 == 0 else 'No'}")  # Четное или нет
        print(f"Divisible by 3: {'Yes' if n % 3 == 0 else 'No'}")  # Делится на 3
        print(f"Divisible by 5: {'Yes' if n % 5 == 0 else 'No'}")  # Делится на 5
        print(f"Prime: {'Yes' if is_prime(n) else 'No'}")  # Простое или нет
        print(f"Perfect square: {'Yes' if is_perfect_square(n) else 'No'}")  # Полный квадрат
        print(f"Number of digits: {len(str(abs(n)))}")  # Количество цифр
    else:
        # Выводим только то что попросили через флаги
        if args.prime:
            print(f"Prime: {'Yes' if is_prime(n) else 'No'}")
        if args.even:
            print(f"Even: {'Yes' if n % 2 == 0 else 'No'}")
        if args.square:
            print(f"Perfect square: {'Yes' if is_perfect_square(n) else 'No'}")


def interactive_mode():
    # Старый режим работы через консоль вопрос ответ
    print("Проверка характеристик числа (Интерактивный режим) ")
    while True:
        n = safe_int_input("Введите целое число: ")  # Просим число
        # Создаем пустой объект args для интерактивного режима
        class DummyArgs:
            prime = False
            even = False
            square = False
            all = True
        analyze_number(n, DummyArgs())  # Запускаем анализ
        
        if not ask_continue():  # Если пользователь сказал нет
            print("Работа программы завершена.")
            break  # Выходим из цикла


def main():
    # Главная функция где всё начинается
    parser = argparse.ArgumentParser(description="Программа для проверки характеристик числа")
    parser.add_argument("number", type=str, nargs="?", help="Число для анализа")  # Позиционный аргумент
    parser.add_argument("--prime", action="store_true", help="Проверить на простоту")  # Флаг простоты
    parser.add_argument("--even", action="store_true", help="Проверить на чётность")  # Флаг четности
    parser.add_argument("--square", action="store_true", help="Проверить на квадрат")  # Флаг квадрата
    parser.add_argument("--all", action="store_true", help="Полный анализ")  # Флаг полного анализа

    args = parser.parse_args()  # Читаем аргументы из командной строки

    # Если число не передано запускаем старый режим
    if args.number is None:
        interactive_mode()
    else:
        # Режим работы через аргументы командной строки
        try:
            n = int(args.number)  # Пытаемся превратить в число
            analyze_number(n, args)  # Запускаем анализ
        except ValueError:
            # Ловим ошибку если ввели буквы
            log_error("ValueError", "Invalid input value.", "converting input to int")
            print("Ошибка: введено не целое число. Подробности в errors.log")
        except Exception as e:
            # Ловим любые другие ошибки
            log_error(type(e).__name__, str(e), "analyzing number")
            print("Произошла непредвиденная ошибка. Подробности в errors.log")


if __name__ == "__main__":
    main()  # Запускаем главную функцию
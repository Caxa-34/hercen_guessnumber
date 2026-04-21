"""Модуль для демонстрации бинарного поиска.
Содержит функции:
- findNum — бинарный поиск в отсортированном списке с подсчётом итераций.
- findNumberBetween — поиск числа в интервале [min_val, max_val]
- guess_number — поиск числа в пользовательском списке.
- helper — основной диалог с пользователем.
"""

def findNumberBetween(number: int, min_val: int, max_val: int) -> list[int]:
    """Ищет число в интервале от min_val до max_val
    Параметры:
        number (int): Искомое значение.
        min_val (int): Нижняя граница интервала
        max_val (int): Верхняя граница интервала
    Возвращает:
        list[int]: Список из двух элементов [number, count], где count — число
                   итераций бинарного поиска. Если число вне диапазона,
                   возвращает пустой список.
    Предупреждение:
        Для больших интервалов (например, от 0 до 1e9) функция создаёт
        гигантский список и может вызвать переполнение памяти.
    """

    if (number > max_val or number < min_val):
        print("Входные данные неверные!")
        return []

    count = findNum(number, list(range(min_val, max_val + 1)))

    return [number, count]

def guess_number(number: int, values: list[int]) -> list[int]:
    """Ищет число в заданном списке и возвращает результат с числом итераций.
    Параметры:
        number (int): Искомое значение.
        values (list[int]): Список целых чисел для поиска.
    Возвращает:
        list[int]: Список из двух элементов [number, count], где count — число
                   итераций бинарного поиска. Если число не найдено,
                   возвращает пустой список.
    """

    count = findNum(number, values)
    if count == -1:
        print("Список не содержит искомое число!")
        return []
    return [number, count]

def findNum(number: int, values: list[int]) -> int:
    """Выполняет бинарный поиск числа в списке и возвращает количество итераций.
    Параметры:
        number (int): Искомое значение.
        values (list[int]): Список целых чисел (будет отсортирован внутри функции).
    Возвращает:
        int: Количество итераций цикла, если число найдено, иначе -1.
    """
    arr = list(values)
    arr.sort()
    count = 0
    left = 0
    right = len(arr) - 1
    while left <= right:
        count += 1
        mid = (left + right) // 2
        if arr[mid] == number:
            return count
        elif arr[mid] < number:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def helper():
    """Организует интерактивный диалог с пользователем.
    Запрашивает искомое число, выбор режима (интервал или список),
    затем вызывает соответствующую функцию поиска и выводит результат.
    """

    res = []
    print("Программа выполняет бинарный поиск вводимого числа в вводимом списке или в интервале между двумя значениями.\n")
    number = int(input("Введите искомое число: "))
    value = int(input("Введите режим (1 — интервал, 2 — список): "))
    if value == 1:
        min_val = int(input("Введите мин. границу интервала поиска: "))
        max_val = int(input("Введите макс. границу интервала поиска: "))
        res = findNumberBetween(number, min_val, max_val)

    if value == 2:
        nums = list(map(int, input("Введите массив целых чисел через пробел: ").split()))
        res = guess_number(number, nums)

    if len(res) == 2:
        print("Искомое значение", res[0], "нашлось с", res[1], "раза")
    else:
        print("Результата нет!")
    

if __name__ == "__main__": # что бы ввод был только если запускают этот файл
    helper()
import time

# Декоратор 1: вывод имени функции
def show_name(func):
    def wrapper(*args, **kwargs):
        print(f"Function name: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

# Декоратор 2: измерение времени выполнения
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.6f} sec")
        return result
    return wrapper

# Декоратор 3: лог запуска и окончания функции
def logger_decorator(func):
    def wrapper(*args, **kwargs):
        print("Run function")
        result = func(*args, **kwargs)
        print("Stop function")
        return result
    return wrapper


import math
# Функции расчетов
def linear(x):
    return 3*x + 2

def square(x):
    return x**2

def cube(x):
    return x**3

def sin_func(x):
    return math.sin(x)

def cos_func(x):
    return math.cos(x)

def logarithm(x):
    if x <= 0:
        raise ValueError("Логарифм определен только для x > 0")
    return math.log(x)

def hyperbola(x):
    if x == 0:
        raise ValueError("Гипербола не определена при x = 0")
    return 1 / x

# Словарь функций для удобного выбора
# ключ: (описание, функция)
FUNCTIONS_DICT = {
    1: ("3x + 2", linear),
    2: ("x^2", square),
    3: ("x^3", cube),
    4: ("sin(x)", sin_func),
    5: ("cos(x)", cos_func),
    6: ("ln(x)", logarithm),
    7: ("1/x", hyperbola)
}

import matplotlib.pyplot as plt
from tabulate import tabulate

# Функция построения графика
def plot_xy_graph(x, y, a=None, b=None, title="График функции"):
    plt.plot(x, y, marker='o')
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(title)
    if a is not None and b is not None:
        plt.xlim(a, b)
    plt.grid(True)
    plt.show()
    return True

# Функция вывода таблицы
def print_xy_table(x, y):
    table = [
        ["X"] + [round(val, 3) for val in x],
        ["Y"] + [round(val, 3) for val in y]
    ]
    print(tabulate(table, tablefmt="grid"))

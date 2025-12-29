from modules import print_xy_table, plot_xy_graph, FUNCTIONS_DICT, timer_decorator, logger_decorator

@timer_decorator
@logger_decorator
def calculate_function_values(func, a, b, step):
    """Расчет векторов X и Y"""
    x_vector = []
    y_vector = []
    x = a
    while x <= b:
        x_vector.append(round(x, 10))
        x += step
    if abs(x_vector[-1] - b) > step/100:
        x_vector.append(b)
    for x_val in x_vector:
        try:
            y_vector.append(func(x_val))
        except Exception:
            y_vector.append(None)
    return x_vector, y_vector

def main():
    print()
    print("Программа для расчёта и визуализации функции")


    print("\nДоступные функции:")
    for key, (desc, _) in FUNCTIONS_DICT.items():
        print(f"{key}. {desc}")
    while True:
        try:
            choice = int(input(f"\nВыберите функцию (1-{len(FUNCTIONS_DICT)}): "))
            if choice in FUNCTIONS_DICT:
                func_desc, selected_function = FUNCTIONS_DICT[choice]
                print(f"Выбрана функция: {func_desc}")
                break
            else:
                print("Ошибка: выберите корректный номер")
        except ValueError:
            print("Ошибка: введите целое число")


    while True:
        try:
            a = float(input("Введите начало интервала (a): "))
            b = float(input("Введите конец интервала (b): "))
            if b <= a:
                print("b должно быть больше a")
                continue
            step = float(input("Введите Чшаг: "))
            if step <= 0:
                print("Шаг должен быть положительным")
                continue
            break
        except ValueError:
            print("Ошибка: введите число")


    x_vec, y_vec = calculate_function_values(selected_function, a, b, step)


    print("\nВектор X:", x_vec)
    print("Вектор Y:", y_vec)


    print("\nТаблица значений:")
    print_xy_table(x_vec, y_vec)


    plot_xy_graph(x_vec, y_vec, a, b, f"График функции: {func_desc}")

if __name__ == "__main__":
    main()

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def input_number(text, min_val, max_val):
    # Цикл while работает, пока ученик не введёт корректное число
    while True:
        s = input(text).strip().replace(",", ".")
        try:
            num = float(s)
        except ValueError:
            print("Ошибка: нужно ввести число.")
            continue

        if num < min_val or num > max_val:
            print(f"Ошибка: число должно быть от {min_val} до {max_val}.")
        else:
            return num


def calc_gpa(grades):
    if len(grades) == 0:
        return 0.0
    total = 0.0
    for g in grades:
        total += g
    return total / len(grades)


def goal_simulator(current_gpa, done_count, target_gpa, left_count):
    if left_count <= 0:
        print("Оставшихся оценок нет.")
        return

    needed_total = target_gpa * (done_count + left_count)
    current_total = current_gpa * done_count
    need_avg = (needed_total - current_total) / left_count

    if need_avg > 5:
        print(f"Цель {target_gpa:.2f} недостижима (нужно в среднем {need_avg:.2f}).")
    elif need_avg < 2:
        print(f"Цель уже выполняется с запасом (нужно от {need_avg:.2f}).")
    else:
        print(f"Чтобы получить {target_gpa:.2f}, нужно в среднем {need_avg:.2f} за {left_count} оценок.")


def main():
    # Учебные данные: [прошлый_GPA, текущий_GPA, часы_учёбы, посещаемость_%]
    X = [
        [3.8, 3.9, 6, 85],
        [4.2, 4.4, 10, 92],
        [3.1, 3.2, 4, 70],
        [4.6, 4.7, 14, 96],
        [3.5, 3.4, 5, 78],
        [4.0, 4.1, 8, 88],
        [2.9, 3.0, 3, 65],
        [4.8, 4.9, 16, 98],
        [3.7, 3.8, 7, 84],
        [4.1, 4.0, 9, 86],
        [3.3, 3.5, 6, 80],
        [4.5, 4.6, 12, 94],
        [3.0, 3.1, 4, 72],
        [4.3, 4.5, 11, 91],
        [3.6, 3.7, 6, 82],
        [4.7, 4.8, 15, 97],
    ]

    # Итоговый GPA (целевая переменная)
    y = [4.0, 4.5, 3.2, 4.8, 3.5, 4.2, 3.1, 4.9, 3.9, 4.1, 3.6, 4.7, 3.2, 4.6, 3.8, 4.9]

    # Делим данные на обучающую (80%) и тестовую (20%) выборки
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    print(f"Модель обучена. Средняя ошибка (MAE) на тесте: {mae:.2f}")

    while True:
        print("\n1 - Текущий GPA и симулятор цели")
        print("2 - Прогноз итогового GPA (модель)")
        print("0 - Выход")
        cmd = input("Выбор: ").strip()

        if cmd == "1":
            n = int(input_number("Сколько оценок ввести? ", 1, 100))
            grades = []
            for i in range(n):
                g = input_number(f"Оценка {i + 1} (2-5): ", 2, 5)
                grades.append(g)

            gpa = calc_gpa(grades)
            print(f"Текущий GPA: {gpa:.2f}")

            target = input_number("Какой GPA хочешь? ", 2, 5)
            left = int(input_number("Сколько ещё оценок будет? ", 0, 100))
            goal_simulator(gpa, len(grades), target, left)

        elif cmd == "2":
            prev_gpa = input_number("GPA за прошлую четверть (2-5): ", 2, 5)
            curr_gpa = input_number("Текущий GPA (2-5): ", 2, 5)
            hours = input_number("Часов учёбы в неделю (0-40): ", 0, 40)
            attend = input_number("Посещаемость в % (0-100): ", 0, 100)

            pred = model.predict([[prev_gpa, curr_gpa, hours, attend]])[0]
            if pred > 5:
                pred = 5.0
            if pred < 2:
                pred = 2.0
            print(f"Прогноз итогового GPA: {pred:.2f}")

        elif cmd == "0":
            break
        else:
            print("Нет такого пункта.")


if __name__ == "__main__":
    main()
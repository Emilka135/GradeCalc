from math import isfinite


def weighted_grade(grades, weights):
    scale = max(weights)
    weights = [w / scale for w in weights]
    total = sum(g * w for g, w in zip(grades, weights))
    return total / sum(weights)


print("GradeCalc")
student = input("Имя студента: ")
print(f"Студент: {student}")

while True:
    try:
        grades = [float(x) for x in input("Оценки через пробел (0–10): ").split()]
        if grades and all(0 <= g <= 10 for g in grades):
            break
    except ValueError:
        pass
    print("Введите хотя бы одну оценку от 0 до 10.")

if len(grades) == 1:
    print(f"Оценка за работу: {grades[0]:g}")
else:
    print(f"Средняя оценка: {sum(grades) / len(grades):.2f}")

    while True:
        values = input("Веса через пробел (Enter — пропустить): ").split()
        if not values:
            break
        try:
            weights = [float(x) for x in values]
        except ValueError:
            print("Введите веса числами.")
            continue

        if len(weights) != len(grades):
            print("Укажите по одному весу для каждой оценки.")
        elif not all(isfinite(w) and w >= 0 for w in weights) or not any(weights):
            print("Веса должны быть неотрицательными, хотя бы один — больше нуля.")
        else:
            print(f"Взвешенная оценка: {weighted_grade(grades, weights):.2f}")
            break

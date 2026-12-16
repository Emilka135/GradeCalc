def weighted_grade(grades, weights):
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
    values = input("Веса через пробел (Enter — пропустить): ").split()
    if values:
        weights = [float(x) for x in values]
        print(f"Взвешенная оценка: {weighted_grade(grades, weights):.2f}")

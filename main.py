def weighted_grade(grades, weights):
    total = sum(g * w for g, w in zip(grades, weights))
    return total / sum(weights)


print("GradeCalc")
student = input("Имя студента: ")
print(f"Студент: {student}")

grades = [float(x) for x in input("Оценки через пробел (0–10): ").split()]
if len(grades) == 1:
    print(f"Оценка за работу: {grades[0]:g}")
elif grades:
    print(f"Средняя оценка: {sum(grades) / len(grades):.2f}")
    values = input("Веса через пробел (Enter — пропустить): ").split()
    if values:
        weights = [float(x) for x in values]
        print(f"Взвешенная оценка: {weighted_grade(grades, weights):.2f}")

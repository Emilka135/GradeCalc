print("GradeCalc")
student = input("Имя студента: ")
print(f"Студент: {student}")

grades = [float(x) for x in input("Оценки через пробел (0–10): ").split()]
if len(grades) == 1:
    print(f"Оценка за работу: {grades[0]:g}")
elif grades:
    print(f"Средняя оценка: {sum(grades) / len(grades):.2f}")

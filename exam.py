from decimal import Decimal, InvalidOperation, ROUND_CEILING


def required_grade(accumulated, target, weight):
    if not 0 < weight <= 1:
        raise ValueError("Вес должен быть больше 0 и не больше 1.")
    return (target - accumulated * (1 - weight)) / weight


def read_number(prompt, upper, positive=False):
    while True:
        try:
            value = Decimal(input(prompt).replace(",", "."))
            in_range = value.is_finite() and 0 <= value <= upper
            if in_range and (not positive or value > 0):
                return value
        except InvalidOperation:
            pass
        print("Вес должен быть больше 0 и не больше 1." if positive
              else "Введите оценку от 0 до 10.")


def main():
    accumulated = read_number("Накопленная оценка: ", 10)
    target = read_number("Желаемая итоговая оценка: ", 10)
    weight = read_number("Вес экзамена: ", 1, positive=True)
    exam = required_grade(accumulated, target, weight)

    if exam <= 0:
        print("Цель уже достигнута даже при нуле за экзамен.")
    elif exam > 10:
        print("Цель недостижима даже при 10 за экзамен.")
    else:
        minimum = exam.quantize(Decimal("0.01"), rounding=ROUND_CEILING)
        print(f"Минимальная оценка за экзамен: {minimum}")


if __name__ == "__main__":
    main()

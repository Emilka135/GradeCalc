import subprocess
import sys
import unittest
from pathlib import Path

from exam import required_grade


def run_calc(*lines):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(Path(__file__).with_name("main.py"))],
        input="Анна\n" + "\n".join(lines) + "\n",
        capture_output=True, encoding="utf-8", check=True, timeout=5
    )
    return result.stdout


class GradeTests(unittest.TestCase):
    def test_single(self):
        self.assertIn("Оценка за работу: 8.5", run_calc("8.5"))

    def test_average(self):
        self.assertIn("Средняя оценка: 7.50", run_calc("6 7 9 8", ""))

    def test_weighted(self):
        self.assertIn("Взвешенная оценка: 9.00", run_calc("6 10", "1 3"))

    def test_limits(self):
        output = run_calc("0 10", "0 1")
        self.assertIn("Средняя оценка: 5.00", output)
        self.assertIn("Взвешенная оценка: 10.00", output)

    def test_invalid_grade(self):
        for value in ("", "текст", "-1", "11", "nan"):
            with self.subTest(value=value):
                output = run_calc(value, "7")
                self.assertIn("Введите хотя бы одну оценку", output)
                self.assertIn("Оценка за работу: 7", output)

    def test_invalid_weights(self):
        for value in ("1", "0 0", "-1 2", "а б", "inf 1"):
            with self.subTest(value=value):
                output = run_calc("6 10", value, "1 3")
                self.assertEqual(output.count("Веса через пробел"), 2)
                self.assertIn("Взвешенная оценка: 9.00", output)


class ExamTests(unittest.TestCase):
    def run_exam(self, *values):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(Path(__file__).with_name("exam.py"))],
            input="\n".join(values) + "\n", capture_output=True,
            encoding="utf-8", check=True, timeout=5
        )
        return result.stdout

    def test_invalid_exam_weight(self):
        for weight in (0, -1, 1.1):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    required_grade(7, 8, weight)

    def test_exam(self):
        self.assertIn("за экзамен: 9.50", self.run_exam("7", "8", "0,4"))

    def test_round_up(self):
        self.assertIn("за экзамен: 3.34", self.run_exam("0", "1", "0.3"))

    def test_full_weight(self):
        self.assertIn("за экзамен: 8.00", self.run_exam("2", "8", "1"))

    def test_exact_ten(self):
        self.assertIn("за экзамен: 10.00", self.run_exam("6", "7.2", "0.3"))

    def test_unreachable(self):
        self.assertIn("Цель недостижима", self.run_exam("4", "9", "0.5"))

    def test_already_reached(self):
        for target in ("3", "4"):
            self.assertIn("Цель уже достигнута", self.run_exam("8", target, "0.5"))

    def test_retry(self):
        output = self.run_exam("abc", "-1", "7", "11", "8", "nan", "0", "1.1", "0.4")
        self.assertEqual(output.count("Введите оценку"), 3)
        self.assertEqual(output.count("Вес должен"), 3)
        self.assertIn("за экзамен: 9.50", output)

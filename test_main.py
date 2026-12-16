import subprocess
import sys
import unittest
from pathlib import Path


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

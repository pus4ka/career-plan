"""День 1. Python: база.

Реши пять задач. Проверка — запусти файл: python day01.py
Пока все assert падают — это нормально, так и должно быть.
"""


def fizzbuzz(n: int) -> list[str]:
    """Верни список от 1 до n по правилам FizzBuzz.

    3 -> "Fizz", 5 -> "Buzz", 15 -> "FizzBuzz", иначе str(число).
    """
    # TODO
    pass


def digit_sum(n: int) -> int:
    """Сумма цифр целого неотрицательного числа. 1234 -> 10."""
    # TODO
    pass


def is_palindrome(s: str) -> bool:
    """Палиндром без учёта регистра и пробелов.

    "А роза упала на лапу Азора" -> True
    """
    # TODO
    pass


def multiplication_table(n: int) -> list[list[int]]:
    """Таблица умножения n x n: результат[i][j] == (i + 1) * (j + 1)."""
    # TODO
    pass


def calc(a: float, op: str, b: float) -> float:
    """Калькулятор: '+', '-', '*', '/'.

    При делении на ноль верни float('inf') и не падай.
    При неизвестной операции подними ValueError.
    """
    # TODO
    pass


if __name__ == "__main__":
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert digit_sum(1234) == 10
    assert digit_sum(0) == 0
    assert is_palindrome("А роза упала на лапу Азора") is True
    assert is_palindrome("привет") is False
    assert multiplication_table(3)[2][2] == 9
    assert calc(2, "+", 3) == 5
    assert calc(2, "/", 0) == float("inf")
    try:
        calc(2, "^", 3)
    except ValueError:
        pass
    else:
        raise AssertionError("для неизвестной операции ожидался ValueError")
    print("Все тесты прошли. Коммить и закрывай день.")

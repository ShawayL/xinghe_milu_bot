import pytest

from bot.services.calculator import CalculationError, calculate


def test_calculate_basic_expression() -> None:
    assert calculate("(1 + 2.5) * 3 / 2") == pytest.approx(5.25)


def test_calculate_unary_minus() -> None:
    assert calculate("-3.5 + 1") == pytest.approx(-2.5)


def test_calculate_division_by_zero() -> None:
    with pytest.raises(CalculationError):
        calculate("10/0")


def test_calculate_invalid_token() -> None:
    with pytest.raises(CalculationError):
        calculate("__import__('os').system('dir')")


def test_calculate_trigonometric_function() -> None:
    assert calculate("sin(pi/2)") == pytest.approx(1.0)


def test_calculate_advanced_functions() -> None:
    assert calculate("sqrt(9) + log(e)") == pytest.approx(4.0)


def test_calculate_pow_and_round() -> None:
    assert calculate("pow(2,3) + round(2.3456, 2)") == pytest.approx(10.35)


def test_calculate_disallow_attribute_call() -> None:
    with pytest.raises(CalculationError):
        calculate("math.sin(1)")

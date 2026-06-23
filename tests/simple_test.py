from testing.testing import (
    calculate_diff,
    calculate_power,
    calculate_quotient,
    calculate_sum,
)


def test_calculate_sum():
    assert calculate_sum(1, 2) == 3


def test_calculate_diff():
    assert calculate_diff(4, 2) == 2


def test_calculate_quotient():
    assert calculate_quotient(8, 2) == 4


def test_calculate_power():
    assert calculate_power(2, 2) == 4

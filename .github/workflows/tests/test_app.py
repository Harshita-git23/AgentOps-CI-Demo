
from app import calculate_total, calculate_discount


def test_calculate_total():
    assert calculate_total(100, 2) == 200


def test_calculate_discount():
    assert calculate_discount(200, 10) == 180

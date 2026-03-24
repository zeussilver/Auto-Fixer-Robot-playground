import pytest
from converter import celsius_to_fahrenheit, fahrenheit_to_celsius, km_to_miles


def test_boiling_point():
    assert celsius_to_fahrenheit(100) == 212.0


def test_body_temperature():
    assert celsius_to_fahrenheit(37) == pytest.approx(98.6)


def test_freezing_point():
    assert celsius_to_fahrenheit(0) == 32.0


def test_negative_temp():
    assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0)


def test_f_to_c_boiling():
    assert fahrenheit_to_celsius(212) == pytest.approx(100.0)


def test_km_to_miles():
    assert km_to_miles(1) == pytest.approx(0.621371)

import pytest
from data_parser import parse_int_safe, parse_float_safe


def test_parse_int_valid():
    assert parse_int_safe("42") == 42
    assert parse_int_safe("0") == 0
    assert parse_int_safe("-7") == -7


def test_parse_int_invalid_string():
    assert parse_int_safe("abc") is None


def test_parse_int_float_string():
    assert parse_int_safe("3.14") is None


def test_parse_int_type_error():
    with pytest.raises(TypeError):
        parse_int_safe([1, 2, 3])


def test_parse_int_none_type_error():
    with pytest.raises(TypeError):
        parse_int_safe(None)


def test_parse_float_valid():
    assert parse_float_safe("3.14") == pytest.approx(3.14)


def test_parse_float_invalid():
    assert parse_float_safe("xyz") is None

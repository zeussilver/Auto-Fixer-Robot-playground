import pytest
from stats import compute_stats


def test_stats_basic():
    result = compute_stats([1, 2, 3, 4, 5])
    assert result["mean"] == pytest.approx(3.0)
    assert result["median"] == 3


def test_stats_even_count():
    result = compute_stats([1, 2, 3, 4])
    assert result["mean"] == pytest.approx(2.5)
    assert result["median"] == pytest.approx(2.5)


def test_stats_single():
    result = compute_stats([42])
    assert result["mean"] == 42
    assert result["median"] == 42


def test_stats_empty():
    result = compute_stats([])
    assert result["mean"] == 0.0
    assert result["median"] == 0.0

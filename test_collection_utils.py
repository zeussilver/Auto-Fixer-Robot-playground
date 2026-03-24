from collection_utils import max_value, min_value, unique_values


def test_max_value_normal():
    assert max_value([1, 5, 3, 9, 2]) == 9


def test_max_value_single():
    assert max_value([42]) == 42


def test_max_value_negative():
    assert max_value([-3, -1, -7]) == -1


def test_max_value_empty():
    assert max_value([]) is None


def test_min_value_normal():
    assert min_value([1, 5, 3, 9, 2]) == 1


def test_min_value_empty():
    assert min_value([]) is None


def test_unique_values():
    assert unique_values([3, 1, 2, 1, 3]) == [1, 2, 3]

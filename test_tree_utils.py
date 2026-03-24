from tree_utils import flatten_list, depth


def test_flatten_simple():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]


def test_flatten_one_level():
    assert flatten_list([1, [2, 3], 4]) == [1, 2, 3, 4]


def test_flatten_deep():
    assert flatten_list([1, [2, [3, [4]]]]) == [1, 2, 3, 4]


def test_flatten_mixed():
    assert flatten_list([[1, 2], [3, [4, 5]]]) == [1, 2, 3, 4, 5]


def test_flatten_empty():
    assert flatten_list([]) == []


def test_flatten_all_nested():
    assert flatten_list([[[1]], [[2]], [[3]]]) == [1, 2, 3]


def test_depth_flat():
    assert depth([1, 2, 3]) == 1


def test_depth_nested():
    assert depth([1, [2, [3]]]) == 3

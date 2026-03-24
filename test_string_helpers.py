from string_helpers import capitalize_words, reverse_string


def test_capitalize_basic():
    assert capitalize_words("hello world") == "Hello World"


def test_capitalize_single_word():
    assert capitalize_words("python") == "Python"


def test_capitalize_already_capitalized():
    assert capitalize_words("Hello") == "Hello"


def test_reverse_string():
    assert reverse_string("abc") == "cba"
    assert reverse_string("hello") == "olleh"

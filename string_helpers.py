def capitalize_words(text):
    """Capitalize the first letter of each word in the text."""
    words = text.split()
    result = " ".join(word.capitalize() for word in words)
    # BUG: missing `return result`


def reverse_string(text):
    """Reverse the given string."""
    return text[::-1]

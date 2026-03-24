def max_value(lst):
    """Return the maximum value in the list, or None if the list is empty."""
    return max(lst)  # BUG: crashes with ValueError on empty list, should handle empty case


def min_value(lst):
    """Return the minimum value in the list, or None if the list is empty."""
    if not lst:
        return None
    return min(lst)


def unique_values(lst):
    """Return sorted unique values from the list."""
    return sorted(set(lst))

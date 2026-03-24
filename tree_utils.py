def flatten_list(nested):
    """Recursively flatten a nested list structure into a single flat list.

    Example: [1, [2, [3, [4]]]] -> [1, 2, 3, 4]
    """
    result = []
    for item in nested:
        if type(item) is list:  # BUG: only checks top-level, should use isinstance + recurse
            result.extend(item)  # BUG: extends with sub-list directly, doesn't recurse
        else:
            result.append(item)
    return result


def depth(nested):
    """Return the nesting depth of a list structure."""
    if not isinstance(nested, list):
        return 0
    if not nested:
        return 1
    return 1 + max(depth(item) for item in nested)

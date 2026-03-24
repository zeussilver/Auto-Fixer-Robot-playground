def parse_int_safe(value):
    """Parse a value to int, return None only for invalid string formats.

    Should raise TypeError for non-string/non-numeric inputs.
    """
    try:
        return int(value)
    except:  # BUG: bare except catches ALL exceptions including TypeError
        return None


def parse_float_safe(value):
    """Parse a value to float, return None for invalid strings."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

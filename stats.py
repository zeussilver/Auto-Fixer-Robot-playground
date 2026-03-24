from math_utils import mean, calculate_median  # BUG: should import calculate_mean, not mean


def compute_stats(numbers):
    """Return a dict with mean and median of the input numbers."""
    return {
        "mean": mean(numbers),
        "median": calculate_median(numbers),
    }

def fibonacci(n):
    """Return the n-th Fibonacci number (0-indexed).

    fibonacci(0) = 0
    fibonacci(1) = 1
    fibonacci(6) = 8
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0

    a, b = 0, 1
    for _ in range(1, n):  # BUG: should be range(1, n + 1) or equivalently range(2, n + 1)
        a, b = b, a + b
    return a  # BUG: should return b

def factorial(n):
    """Calculate the factorial of n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n):  # BUG: should be range(1, n + 1)
        result *= i
    return result


def power(base, exp):
    """Calculate base raised to the power of exp."""
    result = 1
    for _ in range(exp):
        result *= base
    return result

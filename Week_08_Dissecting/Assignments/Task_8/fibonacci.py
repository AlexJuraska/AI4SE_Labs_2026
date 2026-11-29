# 2026-11-29, Implements the Fibonacci sequence recursively.


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number, with F(0) = 0 and F(1) = 1."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print(fibonacci(10))

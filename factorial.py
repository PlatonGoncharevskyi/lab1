def factorial(n: int) -> int:
    """Обчислює факторіал числа n рекурсивно."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    num = 5
    print(f"Факторіал числа {num} = {factorial(num)}")

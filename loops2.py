def power(base: float, exponent: int) -> float:
    """Calculate base ** exponent using a loop (no built-in pow)."""
    if exponent == 0:
        return 1.0

    result = 1.0
    abs_exp = abs(exponent)
    for _ in range(abs_exp):
        result *= base

    return 1.0 / result if exponent < 0 else result


def main() -> None:
    print("Calculate the n-th power of a given number")

    try:
        base = float(input("Enter the base number: ").strip())
        exponent = int(input("Enter the exponent (integer n): ").strip())
    except ValueError:
        print("Invalid input. Provide a number for the base and an integer for the exponent.")
        return

    result = power(base, exponent)
    print(f"{base} ^ {exponent} = {result}")


if __name__ == "__main__":
    main()

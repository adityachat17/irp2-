"""Calculate the sum of digits using recursion only."""


def digit_sum(number):
    """Return the sum of digits of a non-negative integer recursively."""
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


def main():
    number = int(input())
    if number < 0:
        raise ValueError("Please enter a non-negative integer.")
    print(digit_sum(number))


if __name__ == "__main__":
    main()

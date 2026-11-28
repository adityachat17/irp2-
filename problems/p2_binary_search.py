"""Search a sorted list using binary search (without built-in search)."""


def binary_search(values, target):
    """Return the zero-based index of target, or -1 if it is absent."""
    low = 0
    high = len(values) - 1

    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def main():
    n = int(input())
    values = list(map(int, input().split()))
    target = int(input())

    if len(values) != n:
        raise ValueError("The number of integers must match n.")

    print(binary_search(values, target))


if __name__ == "__main__":
    main()

"""Count pairs of distinct indices whose values add up to k."""


def count_pairs(values, target):
    """Count pairs (i, j) where i < j and values[i] + values[j] == target."""
    count = 0
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] + values[j] == target:
                count += 1
    return count


def main():
    n, target = map(int, input().split())
    values = list(map(int, input().split()))

    if len(values) != n:
        raise ValueError("The number of integers must match n.")

    print(count_pairs(values, target))


if __name__ == "__main__":
    main()

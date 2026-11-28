"""Reverse the order of words in a line of text."""


def reverse_words(line):
    """Return the words in reverse order, separated by one space."""
    return " ".join(line.split()[::-1])


def main():
    line = input()
    print(reverse_words(line))


if __name__ == "__main__":
    main()

# IRP-II Assignment 5: Git/GitHub Repository and DSA Coding Problems in Python

**Name:** Aditya Chaturvedi  
**Roll No.:** 2481217  
**Course:** B.Tech CSE

## Repository structure

```text
irp2-/
├── README.md
├── .gitignore
├── problems/
│   ├── p1_reverse_words.py
│   ├── p2_binary_search.py
│   ├── p3_digit_sum.py
│   └── p4_pair_count.py
└── tests/
    ├── p1_input.txt
    ├── p1_expected.txt
    ├── p2_input.txt
    ├── p2_expected.txt
    ├── p3_input.txt
    ├── p3_expected.txt
    ├── p4_input.txt
    └── p4_expected.txt
```

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## How to run

Run the commands below from the repository root. Each command reads the matching sample input from standard input.

| Problem | Command |
|---|---|
| 1 — Reverse word order | `python problems/p1_reverse_words.py < tests/p1_input.txt` |
| 2 — Binary search | `python problems/p2_binary_search.py < tests/p2_input.txt` |
| 3 — Recursive digit sum | `python problems/p3_digit_sum.py < tests/p3_input.txt` |
| 4 — Count pairs | `python problems/p4_pair_count.py < tests/p4_input.txt` |

Compare each program's output with the corresponding `tests/p*_expected.txt` file.

## Problem descriptions

1. **Reverse word order:** Read a line and print its words in reverse order. Example: `I love coding.` becomes `coding love I`.
2. **Binary search:** Read `n`, a sorted list of `n` integers, and a target. Do not use built-in search. Print the target's zero-based index, or `-1` when absent.
3. **Digit sum:** Read a non-negative integer and calculate the sum of its digits using recursion only.
4. **Pair count:** Read `n` and `k), then `n` integers. Count index pairs `(i, j)` for which `i < j` and `arr[i] + arr[j] == k`.

## Git workflow

The assignment workflow uses a development branch named `dev`, followed by a merge into `main`. Changes are committed separately with descriptive messages. The assignment's requirement of commits across at least three different days must be satisfied through genuine work on those days; commit dates are not backdated.

import math
import sys


def count_recursive_factorial(n: int) -> int:
    """Recursive Factorial count is n + 1."""
    return n + 1


def count_iterative_factorial(n: int) -> int:
    """Iterative Factorial count is n."""
    return n


def count_recursive_fibonacci(n: int) -> int:
    """
    Recursive Fibonacci count is the number of recursive function calls
    required to compute Fibonacci.
    For base cases fib(0) and fib(1), calls(0) = 1, calls(1) = 1,
    and calls(n) = 1 + calls(n-1) + calls(n-2).
    """
    if n <= 1:
        return 1
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, 1 + a + b
    return b


def count_iterative_fibonacci(n: int) -> int:
    """Iterative Fibonacci count is n."""
    return n


def count_linear_search(n: int) -> int:
    """Linear Search count is n for worst-case search."""
    return n


def count_binary_search(n: int) -> int:
    """Binary Search count is floor(log2(n)) + 1."""
    return math.floor(math.log2(n)) + 1


def count_bubble_sort(n: int) -> int:
    """Bubble Sort count is n * (n - 1) / 2."""
    return n * (n - 1) // 2


def count_insertion_sort(n: int) -> int:
    """Insertion Sort count is n * (n - 1) / 2."""
    return n * (n - 1) // 2


def generate_observation_table(sizes: list[int]) -> list[str]:
    lines = [
        "Algorithm Execution Observation Table",
        "InputSize RecursiveFactorial IterativeFactorial RecursiveFibonacci IterativeFibonacci LinearSearch BinarySearch BubbleSort InsertionSort",
    ]

    for n in sizes:
        rec_fact = count_recursive_factorial(n)
        iter_fact = count_iterative_factorial(n)
        rec_fib = count_recursive_fibonacci(n)
        iter_fib = count_iterative_fibonacci(n)
        lin_search = count_linear_search(n)
        bin_search = count_binary_search(n)
        bubble_sort = count_bubble_sort(n)
        insertion_sort = count_insertion_sort(n)

        row = f"{n} {rec_fact} {iter_fact} {rec_fib} {iter_fib} {lin_search} {bin_search} {bubble_sort} {insertion_sort}"
        lines.append(row)

    return lines


def main():
    if sys.stdin.isatty():
        try:
            line1 = input().strip()
            while not line1:
                line1 = input().strip()
            k = int(line1)
            tokens = []
            while len(tokens) < k:
                line = input().strip()
                if line:
                    tokens.extend(line.split())
            sizes = [int(x) for x in tokens[:k]]
        except EOFError:
            return
    else:
        raw = sys.stdin.read().split()
        if not raw:
            return
        k = int(raw[0])
        sizes = [int(x) for x in raw[1 : k + 1]]

    table_lines = generate_observation_table(sizes)
    for line in table_lines:
        print(line)


if __name__ == "__main__":
    main()

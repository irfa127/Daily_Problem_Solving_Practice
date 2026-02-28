def print_pattern(n):
    for i in range(1, n + 1, +1):
        print(" " * (n - i) + (str(i)) * (2 * i - 1))
print_pattern(5)

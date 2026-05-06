def primeNum(x):
    if x <= 1:
        return "not a prime number"
    for i in range(2, x):
        if x % i == 0:
            return "not a prime number"
    return "prime number"


print(primeNum(7))
print(primeNum(4))

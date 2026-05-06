# Input: 5
# Output: 120
def finding_fact(x):
    if x == 1:
        return 1
    if x == 0:
        return 1
    if x > 1:
        return x * finding_fact(x - 1)


print(finding_fact(5))
print(finding_fact(25))
print(finding_fact(50))

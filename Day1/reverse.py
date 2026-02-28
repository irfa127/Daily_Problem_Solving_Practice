x = 1234
result = ""
while x > 0:
    y = x % 10
    result = result + str(y)
    x = x // 10
print(result)

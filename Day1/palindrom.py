x = "cababad"
result = ""
for i in range(1, len(x) + 1):
    for j in range(i, len(x) + 1):
        value = x[i:j]
        if value == value[::-1]:
            if len(value) > len(result):
                result = value

print(result)

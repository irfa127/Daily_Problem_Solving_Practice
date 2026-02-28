arr = [1, 2, 3, 4, 6]
target = 6

for i in range(0, len(arr), 1):
    for j in range(i + 1, len(arr), 1):
        if arr[i] + arr[j] == target:
            x = True

print(x)

x = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(x)

 
arr = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(x[i][j])  
    arr.append(row)

 
j = 0
while j < n - 1:
    arr[0][j + 1] = x[0][j]
    j += 1

 
i = 0
while i < n - 1:
    arr[i + 1][n - 1] = x[i][n - 1]
    i += 1

 
j = n - 1
while j > 0:
    arr[n - 1][j - 1] = x[n - 1][j]
    j -= 1

 
i = n - 1
while i > 0:
    arr[i - 1][0] = x[i][0]
    i -= 1

print(arr)
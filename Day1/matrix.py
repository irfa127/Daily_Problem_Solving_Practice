final = []
x = [[1, 2, 3], [4, 5, 6]]
row = len(x)
column = len(x[0])
for i in range(column):
    temp = []
    for j in range(row):
        temp.append(x[j][i])
    final.append(temp)
print(final)

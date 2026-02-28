x = [[2, 2], [1, 2], [3, 4], [7, 8]]
column = len(x[0])
row = len(x)
final = []
for i in range(column):
    temp = []
    for j in range(row):
        temp.append(x[j][i])
    final.append(temp)
print(final)


def finding(matrix):
    row=len(matrix)
    column=len(matrix[0])
    for i in range(0,column,+1):
        for j in range(0,row,+1):
            print(matrix[j][i],end=" ")
        print()
finding([[10,35,11],[47,17,31]])            
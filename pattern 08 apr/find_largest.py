# Input: [3, 7, 2, 9, 5]
# Output: 9
def finding_largest(x):
    max=0
    for i in range(0,len(x),+1):
        if x[i] > max:
            max=x[i]
    print(max)
finding_largest([3, 7, 2, 9, 5])            


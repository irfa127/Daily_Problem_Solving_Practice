
# Input: [1,2,2,3,4,4]
# Output: [1,2,3,4]
def finding_new(x):
    list=[]
    for i in range(0,len(x),+1):
        if x[i] not in list:
            list.append(x[i])
    print(list)  

finding_new([1,2,2,3,4,4])          
        
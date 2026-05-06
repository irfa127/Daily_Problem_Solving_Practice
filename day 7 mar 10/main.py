
def finding(x,k):
    new=[]
    for i in range(0,len(x),k):
        new.append(x[i:i+k])
    print(new)
finding([1,2,3,4,5,6,7,8,9,10],3)
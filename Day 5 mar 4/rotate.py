
def finding(x,k):
    a=""
    b=""
    for i in range(0,len(x)-k):
        a=a+x[i]
    for j in range(len(x)-1,k,-1):
        b=b+x[j]
    print(b)
    print(a)        
finding("superman",3)


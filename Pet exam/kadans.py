
def finding(x):
    sum=0
    max=0
    add=0
    big_max=0
    for i in range(0,len(x),+1):
        if x[i] >=0:
            sum+=(x[i])
        else:
            add=x[i]
    print(add-sum)            
            
         
                  

finding([-2,1,-3,4,-1,2,1,-5,4])

def leader(x):
    leader=[]
    for i in range(0,len(x),+1):
        max=0
        for j in range(i+1,len(x),+1):
            if x[j] > max:
                max=x[j]
        if x[i] > max:
            leader.append(x[i])
    print(leader)                
leader([16,17,4,3,5,2])   
leader([5,4,3,2,1])    
leader([4,5,2,10,8])           
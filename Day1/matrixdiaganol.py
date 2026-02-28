
x=[[5,0,0],[0,5,0],[0,5,0]]
sum=x[0][0]
flag =  True
for i in range(len(x)):
    for j in range(len(x[i])):
        if i == j:
           if  sum != x[i][j]:
               flag = True
           else:
               flag = False
              
     
               
            
print(flag)
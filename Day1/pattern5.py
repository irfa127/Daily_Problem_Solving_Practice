n= 10

for i in range(1,n+1):
    if i==1 or n==i:
       print(n*"* ")
    else:
         print("*" + (n-2)*"  " +" *")
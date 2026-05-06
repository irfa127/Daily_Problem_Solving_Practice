
def Bumrah(wicket):
    # count=0
    max=0
    max_value=''
    m=0
  
    for i in range(0,len(wicket),+1):
      
        count=0
        for k in range(0,len(wicket[i]),+1):
            if wicket[i][k]=="W":
                count=count+1
               
        # print(count)
              
        if count > max:
            max=count
            m+=i

            max_value=wicket[i][k]
    print(max_value) 
    print(m)       
                 
          
            


Bumrah([
    ["B", "B", "B"],
    ["B", "W", "B"],
    ["W", "B", "B"],
    ["B", "W", "B"],
    ["W", "W", "B"]
])

# def matrix(x):
#     for i in range(0,len(x),+1):
#         for j in range(0,len(x[i]),+1):
#             print(x[i][j],end=" ")
#         print()    
# matrix([
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]])
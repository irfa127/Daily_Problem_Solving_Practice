"""
*
* *
* * *
* * * *
"""
def print_triangle(x):
    for i in range(1,x+1,+1):
        for j in range(i):
            print("*",end=' ')
        print()    
print_triangle(4)        
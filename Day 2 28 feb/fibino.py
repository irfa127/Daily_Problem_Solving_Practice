
# The Fibonacci sequence is the integer sequence where the first two terms are 0 and 1. After that, the next term is defined as the sum of the previous two terms.

# The recurrence relation defines the sequence Fn of Fibonacci numbers:

# Fn = Fn-1 + Fn-2 with seed values F1 = 0 and F2 = 1

# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34

# fibonacci(1) = 0;
# fibonacci(4) = 2;
# fibonacci(6) = 5;

def fibonacci(n):
    a=0
    b=1
    if n == 1:
        print(a)
    elif n == 2:
        print(b)
    else:
        for i in range(3,n+1):
            temp=a+b
            a=b
            b=temp
        print(b)    

fibonacci(1) 
fibonacci(4) 
fibonacci(6)    
fibonacci(8) 
fibonacci(2) 
fibonacci(0)                
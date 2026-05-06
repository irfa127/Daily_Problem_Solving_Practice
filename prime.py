def finding_minum_prime(x):
    
    prime=max(x)
   

    for i in range(0, len(x)):
        m = x[i]
        count = 0
        for j in range(2, m, +1):
            if m % j == 0:
                count += 1
        print(m, count)
        if count == 0:
            if m <= prime :
                prime = m
    print(prime)            
            
  


finding_minum_prime([  12,13,17])
# 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47

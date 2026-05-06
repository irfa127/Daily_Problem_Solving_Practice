# def max_number(x):
#     max=0
#     for i in range(len(x)):
#         arr=[]
#         for j in range(i,len(x)):
#             if x[j] not in arr:
#                 arr.append(x[j])
#             else:
#                 break

#         if max < len(arr):
#             max=len(arr)

#     print(max)

# max_number("abcdabcab")

n = 5
# for i in range(1,n+1):
#     print(i*' *')

# for i in range(n-1 , 0 ,-1):
#     print(i*' *')

# for i in range(1,n+1):
#     print((n-i)*' '+i*' *')  #(n-i)*' '+i  #this space  i*' *'  # star

# for i in range(n-1 , 0 ,-1):
#     print((n-i)*' '+i*' *')

# for i in range(1,n+1):
#     if i == 1 or i ==n:
#        print(n*' *')
#     else:
#        print(' *' + "  "*(n-2) +' *')


n = 10

arr = [1, 2, 3, 4, 5, 6, 7]

if len(arr) < n:
    n = n % len(arr)


rotate = arr[n:] + arr[:n]
print(rotate)

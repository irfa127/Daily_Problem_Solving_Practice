# Input: "hello"
# Output: "olleh"
def reverse(x):
    reverse=" "
    for i in range(0,len(x),+1):
        reverse=x[i]+reverse
    print(reverse)  
reverse("hello")      

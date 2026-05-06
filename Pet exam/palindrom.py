
def palindrome(x):
    new=''
    for i  in range(len(x)):
        new=x[i]+new
    if new == x:
        print('palindrome')
    else:
        print('not a palindrome')    

palindrome('mom')
palindrome('mome')

def bracket_match(bracket_string):
    count = 0
    for ch in bracket_string:
        if count < 0:
            print(False)
            return
        if ch == '(':
            count += 1
        elif ch == ')':
            count -= 1

    if count == 0:
        print(True)
    else:
        print(False)

bracket_match("((()))")        
bracket_match("())(")
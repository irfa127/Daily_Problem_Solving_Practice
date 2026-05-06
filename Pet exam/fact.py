
def finding(fact):
    if fact == 0:
        return 1
    if fact == 1:
        return 1
    if fact > 1:
        return fact*finding(fact-1)
print(finding(5))      

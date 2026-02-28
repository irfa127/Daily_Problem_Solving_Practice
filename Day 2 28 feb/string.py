# There are three types of edits that can be performed on strings: insert a character, remove a character (or) replace a character.
# Given two strings, write a function to check if they are one edit (or zero edits) away.


# pale, ple - True
# pales, pale - True
# pale, bale - True
# pale, bake - False


def function(x, y):
    left = list(x)
    right = list(y)
    total = left + right
    count = {}
    for i in range(0, len(total)):
        if total[i] not in count:
            count[total[i]] = 1
        else:
            count[total[i]] += 1
    # print(type(count["l"]))
    if count["l"] >= 2:
        return True
    else:
        return False


print(function("pale", "ple"))
print(function("pales", "pale"))
print(function("pale", "bale"))
print(function("pale", "bake"))

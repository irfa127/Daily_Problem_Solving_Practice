# Given an array, find the length of the longest contiguous subarray that is strictly increasing.
# Example:
# Input: [1, 3, 5, 4, 7] | Output: 3
# Explanation: here 1,3,5 is strictly increasing , but again 4 and 7 are not,
# So the longest subArray is [1,3,5] and length is 3


def finding(x):
    new = []
    for i in range(0, len(x) - 1, +1):
        if x[i] < x[i + 1]:
            new.append(x[i])
    print(len(new))

finding([1, 3, 5, 4, 7])

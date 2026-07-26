'''
Given a positive integer num, return true if num is a perfect square or false otherwise.

A perfect square is an integer that is the square of an integer. In other words, it is the product of some integer with itself.

You must not use any built-in library function, such as sqrt.

 

Example 1:

Input: num = 16
Output: true
Explanation: We return true because 4 * 4 = 16 and 4 is an integer.
Example 2:

Input: num = 14
Output: false
Explanation: We return false because 3.742 * 3.742 = 14 and 3.742 is not an integer.
'''
# Solution 1
def isPerfectSquare(num):
    if num <= 0:
        return False
    factors = set()
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            factors.add(i)      
            factors.add(num // i)
    for fac in factors:
        if (fac ** 2)  == num:
            return True
    return False


# Solution 2 in a very optimize way
def isPerfectSquare(num):
    if num <= 0:
        return False
    num2 = num **0.5
    if num2 == int(num2):
        return True
    return False

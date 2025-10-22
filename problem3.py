"""Write a function to check if a number is even.

Example:
Input: 4
Output: True """

number = int(input("Type any number from 1-20. Is this number even? True or False: "))

def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(number))



# Write a program to find the maximum of the numbers in a list using the reduce function.

from functools import reduce

l = [122, 34, 433, 555, 533, 522, 6232]

def greater(a, b):
    if(a>b):
        return a
    return b

print(reduce(greater, l))

# Write a program to filter a list of numbers which are divisible by 5.
def divisible5(n):
    if(n%5 == 0):
        return True
    return False

a = [122, 34, 433, 555, 533, 522, 6232]

f = list(filter(divisible5, a))
print(f)
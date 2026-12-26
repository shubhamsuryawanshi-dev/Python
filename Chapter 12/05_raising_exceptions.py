a = int(input("Enter a number: "))
b = int(input("Enter a second number: "))

if(a == 0 or b == 0):
    raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero")
else:
    print(f"The Division a/b is {a/b}")
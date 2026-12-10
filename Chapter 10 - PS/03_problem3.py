class Demo:
    a = 4

o = Demo()
print(o.a) # Prints the class attribute bcuz instance attribute is not present.
o.a = 0 # Intance atrribute is set 
print(o.a) # Prints the instance attribute bcuz instance attribute is present.
print(Demo.a) # prints the class attribute 
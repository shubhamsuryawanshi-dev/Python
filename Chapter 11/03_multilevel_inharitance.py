class Employee:
    a = 1 

class Programmer(Employee):
    b = 2

class manager(Programmer):
    c = 3

o = Employee()
print(o.a) # prints the attribute of
# print(o.b) # Shows an error as there is no attribute in Employee class

o = Programmer()
print(o.a, o.b)

o = manager()
print(o.a, o.b, o.c)
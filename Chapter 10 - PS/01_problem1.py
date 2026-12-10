class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("shubham", 1000000000, 411015)
print(p.name, p.salary, p.pin)
h = Programmer("Harry", 12000000, 411015)
print(h.name, h.salary, h.pin)
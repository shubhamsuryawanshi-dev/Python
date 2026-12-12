class Employee:
    a = 1
    @classmethod # is used to define a class method that can access class attributes and methods without needing an instance of the class.
    def show(cls):
        print(f"The class value of a is {cls.a}")

e = Employee()
e.a = 45

e.show()
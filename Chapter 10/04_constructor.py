class Empolyee: 
    language = "Python" 
    salary = 100000000  

    # dunder (__init__) method which is automatically called 
    def __init__(self, name, salary, language):
        self.name = name # why we using self because we want to access the attributes of the class using self.
        self.salary = salary 
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning!")

shubham = Empolyee("shubham", 1200000, "Javascript") # You can pass the values to the constructor and it will automatically assign the values to the attributes of the class.
print(shubham.name, shubham.salary, shubham.language)

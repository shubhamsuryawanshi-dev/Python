class Empolyee: 
    language = "Python" 
    salary = 100000000  

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod # This is a static method which means we can call this method without creating an object of the class. We can call this method using the class name.
    def greet():
        print("Good morning!")

shubham = Empolyee() 
shubham.language = "Javascript"
shubham.getInfo() # It convert to Employee.getInfo(shubham) and then it will pass the object shubham to the method getInfo. 
                  # So, we can access the attributes of the class using self.
shubham.greet()
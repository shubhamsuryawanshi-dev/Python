class Employee:
    company = "ITC"
    name = "shubham"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class coder:
    language = "Python"
    def printlang(self):
        print(f"Out of all the languages here is your language: {self.language}")

class Programmer(Employee, coder): # Inheritate class
    company = "ITC Infotech"
    def showlang(self):
        print(f"The company is {self.company} and he is good with {self.language} language")


a = Employee()
b = Programmer()

b.show()
b.printlang()
b.showlang()
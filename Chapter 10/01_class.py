class Empolyee: # This is a class
    language = "Py" # This is a class attribute
    salary = 100000000  # This is another class attribute


shubham = Empolyee() # shubham is an object of class Empolyee
shubham.name = "Shubham" # This is an instance attribute
print(shubham.name, shubham.language, shubham.salary) # This is how we can access the attributes of a class using an object

rohan = Empolyee() 
rohan.name = "Rohan"
print(rohan.name, rohan.language, rohan.salary) 

# Here name is instance attribute and salary and  language are class attributes. as they directly belong to the class.
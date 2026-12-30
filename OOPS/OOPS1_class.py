
# Classes allow you to create user-defined data structures. Classes define functions called methods, 
# which identify the behaviors and actions that an object created from the class can perform with its data.

class Employee:
    
    emp_type = "full-time" # Class Attributes: Use to define properties that should have the same value for every class instance.

    def __init__(self, name, age, salary):
        self.name = name # Instance Attributes: Use to define properties that should have different values for every class instance.
        self.age = age
        self.salary = salary

    # instance method: are functions that you define inside a class and can only call on an instance of that class.
    def display_employee(self):
        print(f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}")

    def update_salary(self, new_salary):
        self.salary = new_salary
        print(f"Salary updated to: {self.salary}")

     # Implement __str__() only when you need a prettier format. Add it if your object needs to be printed directly for users, 
     # reports, or formatted strings without exposing internal class names or raw attributes.
     # End-users & UI output
    def __str__(self): 
        return f"Employee(Name: {self.name}, Age: {self.age}, Salary: {self.salary}, Type: {Employee.emp_type})"

    # Implement __repr__() on every custom class. Because Python falls back to __repr__() whenever __str__() is missing, 
    # defining __repr__() first ensures your objects are always readable in logs, tracebacks, and lists.
    # Developers & debugging logs
    def __repr__(self):
        return f"Employee(name={self.name!r}, age={self.age!r}, salary={self.salary!r})"


emp1 = Employee("John Doe", 30, 50000)  # Creating an instance of Employee
print(emp1)  # Calling __str__ method
emp1.update_salary(60000)  # Calling update_salary method
emp1.display_employee()  # Calling display_employee method
print(repr(emp1))  # Calling __repr__ method


emp2 = Employee("Jane Smith", 28, 55000)  # Creating another instance of Employee
print(emp2)  # Calling __str__ method
print(repr(emp2))  # Calling __repr__ method

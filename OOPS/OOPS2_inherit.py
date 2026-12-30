### inheritance allows a child class to reuse and extend attributes and methods from a parent class

# Parent (Base) Class
class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def get_details(self):
        return f"ID: {self.emp_id} | Name: {self.name}"

    def work(self):
        return f"{self.name} is working on general tasks."

    def show_emp_id(self):
        return f"Employee ID: {self.emp_id}"

# Child (Derived) Class
class Developer(Employee):
    def __init__(self, name, emp_id, programming_language):
         #class super() is a built-in function that returns a temporary proxy object allowing a child class (subclass) 
         # to call methods and access properties from a parent or sibling class
        super().__init__(name, emp_id)  # Call the constructor of the parent. 
        self.programming_language = programming_language

    def get_details(self):
        # Override the parent method to include programming language
        return f"ID: {self.emp_id} | Name: {self.name} | Language: {self.programming_language}"

    def work(self):
        # Override the parent method to specify developer tasks
        return f"{self.name} is coding in {self.programming_language}."

    def hobby(self):
        # This method is unique to the Developer class and not present in the Employee class
        return f"{self.name} enjoys solving coding challenges in {self.programming_language}."  


dev = Developer("Samrat", 102, "Python")
print(dev.get_details())  # Calls the overridden method in Developer class
print(dev.work())  
print(dev.hobby())  # Calls the unique method in Developer class    


emp = Employee("John Doe", 101)
print(emp.get_details())  # Calls the method in Employee class
print(emp.work())  # Calls the method in Employee class
print(emp.show_emp_id())  # Calls the method in Employee class

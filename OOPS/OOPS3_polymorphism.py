
### Python does not natively support traditional compile-time polymorphism 
# because it is a dynamically typed, interpreted language; 
# instead, it relies almost entirely on run-time polymorphism

"""
1. Compile-Time Polymorphism (Simulated in Python)

In statically typed languages, you can write multiple methods with the exact same name but 
different parameter types or counts. The compiler decides which one to run before the code executes.

In Python, defining two methods with the same name simply causes the second one to overwrite the first. 
To achieve the same effect, Python uses default arguments, variable-length arguments (*args)
"""

class Calculator:
    # Simulating method overloading with default arguments
    def add(self, a, b, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(2, 3))      # Output: 5
print(calc.add(2, 3, 4))   # Output: 9


"""
2. Run-Time Polymorphism (Native to Python)

Run-time polymorphism occurs when the specific method to execute is determined while the 
program is running, based on the actual object calling it. Python handles this seamlessly in two ways:
"""

### 2.1 : Method Overriding (Inheritance)
# A child class provides a specific implementation of a method that is already defined in its parent class.

# see OOPS2_inheritance.py for example


### 2.2 : Duck Typing
# Python doesn't care about an object's class hierarchy—only whether it has the required method or attribute at run time 
# ("If it walks like a duck and quacks like a duck, it's a duck").

class Car:
    def move(self):
        return "Driving..."

class Boat:
    def move(self):
        return "Sailing..."

def start_journey(vehicle: object):
    # Python checks if .move() exists at run time
    print(vehicle.move())

start_journey(Car()) # Output: Driving...

start_journey(Boat()) # Output: Sailing...

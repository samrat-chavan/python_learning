# Encapsulation in Python bundles data (attributes) and methods inside a class while restricting direct access 
# to internal details to prevent accidental modification. 
# Unlike Java or C++, Python uses naming conventions:
    #--> a single underscore (_) for protected attributes 
    #--> a double underscore (__) for private attributes 
# —rather than strict access modifier keywords.

class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner                  # public attribute 
        self._account_type = "Saving"       # protected attribute
        self.__balance = initial_balance    # private attribute

    # public method to safely add money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Deposit amount must be positive.")

    # Public method to safely withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}. Remaining balance: ${self.__balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

    # Getter method to read the private balance
    def get_balance(self):
        return self.__balance

    # Setter method to update owner name
    def set_name(self, new_name):
        if type(new_name) == str:
            self.owner = new_name
        else:
            print("invalid name")



# --- Usage ---
account = BankAccount("Alice", 1000)

# Accessing public attribute works directly
print(account.owner)  # Output: Alice

# Interacting via public methods works with validation
account.deposit(500)  # Output: Deposited $500. New balance: $1500
account.withdraw(200) # Output: Withdrew $200. Remaining balance: $1300

# Attempting to access Private attribute directly fails
try:
    print(account.__balance)
except AttributeError as e:
    print("Error:", e) # Output: Error: 'BankAccount' object has no attribute '__balance'

# Access Procted attribute. 
# Protected members should not be accessed outside the class hierarchy, but Python does not enforce this rule strictly.
print(account._account_type)

# Reading the balance safely through the getter
print(account.get_balance()) # Output: 1300

account.set_name("Samrat")
print(account.owner)
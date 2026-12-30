### Abstraction in Python is an object-oriented programming (OOP) concept that hides 
# complex internal implementation details and exposes only the essential features of an object.

# To create an abstract class, we can inherit from ABC and use the @abstractmethod decorator 
# to define methods that subclasses are forced to implement.

from abc import ABC, abstractmethod

# 1. Define the Abstract Base Class (Interface)
class PaymentGateway(ABC):

    @abstractmethod
    def process_payment(self, amount):
        """Subclasses MUST implement this method"""
        pass

    # Concrete/regular method (shared logic)
    def receipt(self, amount):
        print(f"Receipt generated for ₹{amount}.")


# 2. Create Concrete Subclasses (Implementations)
class UPIPayment(PaymentGateway):
    def process_payment(self, amount):
        print(f"Connecting to UPI server... Paid ₹{amount} via UPI.")
        # logic

class CardPayment(PaymentGateway):
    def process_payment(self, amount):
        print(f"Verifying CVV and bank... Paid ₹{amount} via Credit Card.")
        # logic


# 3. Usage
# gateway = PaymentGateway()  # TypeError: Can't instantiate abstract class PaymentGateway without an implementation for abstract method 'process_payment'

upi = UPIPayment()
upi.process_payment(500)
upi.receipt(500)

card = CardPayment()
card.process_payment(1200)
card.receipt(1200)


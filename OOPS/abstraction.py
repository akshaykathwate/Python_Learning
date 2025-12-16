"""
ABSTRACTION IN PYTHON – COMPLETE ONE FILE EXAMPLE
-------------------------------------------------
Concepts Covered:
✔ Abstract Base Class (ABC)
✔ Interface-like behavior
✔ Abstract methods
✔ Concrete methods in abstract class
✔ Multiple inheritance (multiple interfaces)
✔ Constructor in abstract class
✔ Polymorphism
✔ Dependency Inversion
✔ Runtime enforcement
✔ Duck typing comparison
✔ Interview corner cases
"""

from abc import ABC, abstractmethod
from datetime import datetime



# INTERFACE 1

class PaymentGateway(ABC):
    """Interface-like abstract class"""

    @abstractmethod
    def pay(self, amount):
        pass


# INTERFACE 2 (Multiple inheritance)
class Refundable(ABC):
    """Second interface"""

    @abstractmethod
    def refund(self, amount):
        pass



# ABSTRACT CLASS

class Transaction(PaymentGateway, Refundable):
    """
    Abstract class implementing multiple interfaces
    """

    def __init__(self):
        # Abstract class CAN have constructor and variables
        self.created_at = datetime.now()

    def transaction_time(self):
        # Concrete method inside abstract class
        return self.created_at.strftime("%d-%m-%Y %H:%M:%S")



# CONCRETE IMPLEMENTATION 1

class GooglePay(Transaction):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Google Pay")

    def refund(self, amount):
        print(f"Refunded ₹{amount} via Google Pay")



# CONCRETE IMPLEMENTATION 2

class PhonePe(Transaction):
    def pay(self, amount):
        print(f"Paid ₹{amount} using PhonePe")

    def refund(self, amount):
        print(f"Refunded ₹{amount} via PhonePe")



# POLYMORPHISM + DEPENDENCY INVERSION

def process_payment(gateway: PaymentGateway):
    """
    Depends on abstraction, not implementation
    """
    gateway.pay(500)



# DUCK TYPING (WITHOUT ABSTRACTION)

class CashPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} in cash")



# INCOMPLETE IMPLEMENTATION (CORNER CASE)

class IncompleteGateway(Transaction):
    def pay(self, amount):
        print("Paying...")  # refund() missing → still abstract



# MAIN EXECUTION

if __name__ == "__main__":

    gpay = GooglePay()
    phonepe = PhonePe()

    process_payment(gpay)
    process_payment(phonepe)

    print("Transaction Time:", gpay.transaction_time())

    # Duck typing example (works, but unsafe)
    process_payment(CashPayment())

    # ❌ Runtime error (cannot instantiate abstract class)
    # obj = IncompleteGateway()

from datetime import datetime

class BankAccount:
    """
    BankAccount demonstrates FULL ENCAPSULATION in Python
    -----------------------------------------------------
    Concepts used:
    - Private variables
    - Protected variables
    - Public methods
    - Getter & Setter
    - @property
    - Validation
    - Read-only data
    - Name mangling
    """

    # Class variable (shared)
    bank_name = "Secure Bank"

    def __init__(self, account_no, holder_name, balance):
        # PUBLIC variable (accessible everywhere)
        self.holder_name = holder_name

        # PROTECTED variable (convention-based)
        self._account_no = account_no

        # PRIVATE variables (data hiding)
        self.__balance = balance
        self.__created_at = datetime.now()

    # ----------------- READ ONLY PROPERTY -----------------
    @property
    def created_at(self):
        """
        Read-only property
        User can read but NOT modify
        """
        return self.__created_at

    # ----------------- GETTER -----------------
    @property
    def balance(self):
        """
        Getter for private balance
        """
        return self.__balance

    # ----------------- SETTER -----------------
    @balance.setter
    def balance(self, amount):
        """
        Setter with validation
        Prevents invalid data modification
        """
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

    # ----------------- BUSINESS LOGIC -----------------
    def deposit(self, amount):
        """
        Controlled modification using method
        """
        if amount <= 0:
            print("Invalid deposit amount")
            return
        self.__balance += amount
        print(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        """
        Controlled access with rules
        """
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}")

    # ----------------- PRIVATE METHOD -----------------
    def __internal_log(self, message):
        """
        Private method (cannot be accessed outside)
        """
        print(f"[LOG]: {message}")

    # PUBLIC method calling PRIVATE method
    def show_details(self):
        self.__internal_log("Fetching account details")
        print(f"Holder Name : {self.holder_name}")
        print(f"Balance     : ₹{self.__balance}")

class SavingsAccount(BankAccount):
    """
    Child class accessing encapsulated data properly
    """
    def show_account_no(self):
        # Accessing PROTECTED member
        print(f"Account No : {self._account_no}")

    def apply_interest(self):
        # Accessing balance via PUBLIC interface
        interest = self.balance * 0.05
        self.deposit(interest)


# Creating object
acc = BankAccount(101, "Akshay", 5000)

# Accessing public variable
print(acc.holder_name)

# Accessing encapsulated data safely
print("Balance:", acc.balance)

# Controlled modification
acc.deposit(2000)
acc.withdraw(3000)

# Setter usage
acc.balance = 8000
print("Updated Balance:", acc.balance)

# Read-only property
print("Account Created At:", acc.created_at)

# ❌ Direct access blocked
# print(acc.__balance)        # ERROR
# acc.created_at = "today"   # ERROR

print(datetime.now().date().day)

class ATM:
    def __init__(self, balance=0):
        self.__balance = balance

    def check_balance(self):
        """Display the current balance"""
        print(f"🏦 Your balance is: ${self.__balance}")

    def deposit(self, amount):
        """Deposit money into the account"""
        if amount > 0:
            self.__balance += amount
            print(f"💰 ${amount} deposited successfully!")
        else:
            print("❌ Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money if sufficient balance"""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"💵 ${amount} withdrawn successfully!")
        else:
            print("⚠️ Insufficient balance or invalid amount.")
user1 = ATM(2000)

user1.check_balance()
user1.deposit(400)
user1.check_balance()
user1.withdraw(500)
user1.check_balance()
user1.withdraw(2500) 

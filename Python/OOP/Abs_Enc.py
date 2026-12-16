# # Abstruction: hide unnecessary items from the users.

class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
    def start(self):
        self.acc = True
        self.clutch = True
        print("Car Started...")
car = Car()
car.start()

# #Encapsulation: data and function into a single unit object or class

#Practise problem
class Account:
    def __init__(self, balance, account_no):
        self.balance = balance
        self.accountNo = account_no;
        print(f"Banlance: ${self.balance}")

    def debit(self, amount):
        self.balance -= amount
        print(f"Debit amount is: ${amount}")
        print(f"After debit balance is now: ${self.balance}")

    def credit(self, amount):
        self.balance += amount
        print(f"Credit amount: {amount}")

    def printing(self):
        print(f"Final balance is: ${self.balance}")
    
myAcc = Account(10000, 1234)
myAcc.debit(500)
myAcc.credit(2000)
myAcc.printing()

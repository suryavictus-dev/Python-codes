class BankAccount:
    def __init__(self, name, balance):
        # constructor -> object create aagumbothu run aagum 
        self.name = name 
        self.balance = balance 
          
    def deposit(self, amount):
        # deposit panna -> balance increase aagum 
        self.balance += amount 
        print("Balance after deposit:", self.balance)

    def withdraw(self, amount):
        # withdraw panna -> balance reduce aagum 
        if amount <= self.balance:
            self.balance -= amount   # -= use panna vendum, <= wrong
            print("Balance after withdraw:", self.balance)
        else:
            print("Insufficient balance in your account, try next time!") 
    

# object create panrom (customer details)
acc = BankAccount("Sivasurya.S", 1005000)
acc.deposit(20000)
acc.withdraw(5000)

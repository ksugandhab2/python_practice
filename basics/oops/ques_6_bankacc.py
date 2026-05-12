class BankAccount:
    def __init__(self,balance):
        self.balance=balance
        
    def deposit(self,amount):
        self.balance+=amount
        print(f"Balance after deposit: {self.balance}")
    
    def withdraw(self,amount):
        if amount<= self.balance:
            print(f"Balance after withdrawal: {self.balance}")
        else:
            print(f"Insufficient funds. Current balance: {self.balance}")

ba=BankAccount(1000)
ba.deposit(500)
ba.withdraw(200)
ba.withdraw(2000)




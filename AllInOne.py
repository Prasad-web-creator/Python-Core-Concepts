

class BankAccount:
    def __init__(self,name,account_no,balance):
        self.name = name
        self.account_no = account_no
        self.balance = balance
        
    def Deposit(self,amount):
        self.balance+=amount
        print(f"Your amount : {amount} is deposit to the bank account no : {self.account_no}")
        
    def Withdraw(self,amount):
        if self.balance > amount:
            self.balance-=amount
            print(f"Amount : {amount} is withdraw from the bank account no : {self.account_no}")
        
    def Balance(self):
        print(f"Your account balance is : {self.balance}")
            

class SimpleAccount(BankAccount):
    def __init__(self,name,account_no,balance,interest_rate):
        super().__init__(name,account_no,balance)
        self.interest_rate = interest_rate
        
    def addInterest(self):
        interest = self.balance*self.interest_rate / 100
        self.balance+=interest
        print(f"Interest Added: {interest}")
        
        
        
class CurrentAccount(BankAccount):
    def __init__(self, name, account_no, balance, overdraft_limit):
        super().__init__(name, account_no, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrawn {amount}. Balance: {self.balance}")
        else:
            print("Overdraft limit exceeded")


s1 = SimpleAccount("Ram",123456789,1200,5)
s1.Deposit(1000)
s1.Deposit(1000)

s1.Balance()
            
            
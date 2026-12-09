class BankAccount:
    count = 0
    bankname = "SBI"
    def __init__(self,account_holder,account_number,balance):
        self.__account_holder = account_holder
        self.__account_number = account_number
        self.___balance = balance
        BankAccount.count +=1  
    def deposit(self,amount):
        if amount <= 0:
            print(f"amount should be more then 0")
        else:
            self.___balance += int(amount)
            print(f"amount deposited: {amount}")
            print(f"current amount: {self.___balance}")

    def withdraw(self,amount):
        if amount <= 0:
            print("Please enter number more then 0")

        elif amount <= self.___balance:
           self.___balance -= int(amount)
           print(f"current balance is {self.___balance}")
        else:
            print(f"Insufficient balance")

    def checkBalance(self):
        print(f"Your current balance is: {self.___balance}")

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance):
        super().__init__(account_holder, account_number, balance)

    def calculate_interest(self):
        interest = self.balance * 0.12
        print(f"Interest is {interest}")




savings = SavingsAccount("amit","3",100)

savings.calculate_interest()



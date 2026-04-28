class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # "protégé"

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance
    
    def __str__(self):
        return "c'est un compte en banque"

moncompte = BankAccount(5000)

moncompte.deposit(750)

#print(moncompte.__balance)

print(moncompte.get_balance())
class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0
    def info(self):
        print(f"Hesap bilgileri:\nHesap sahibi: {self.name}\nBakiye: {self.balance} TL")
    def deposit(self, amount):
        self.balance += amount
        print(f"Hesabınıza {amount} TL yatırıldı. Yeni bakiye: {self.balance} TL")
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Yetersiz bakiye! Güncel bakiye: {self.balance} TL")
        else:
            self.balance -= amount
            print(f"Hesabınızdan {amount} TL çekildi. Yeni bakiye: {self.balance} TL")

account1 = BankAccount("Akın")
account1.info()
account1.deposit(1000)
account1.withdraw(500)
account1.withdraw(600)



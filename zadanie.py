import datetime

class Transaction:
    def __init__(self, amount, transaction_type):
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = datetime.datetime.now()

    def __str__(self):
        return f"{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')} | {self.transaction_type}: {self.amount} PLN"

class Account:
    def __init__(self, account_number, owner):
        self.account_number = account_number
        self.owner = owner
        self.__balance = 0.0  # Atrybut prywatny
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(Transaction(amount, "WPŁATA"))
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append(Transaction(amount, "WYPŁATA"))
            return True
        print("Błąd: Niewystarczające środki lub błędna kwota.")
        return False

    def get_balance(self):
        return self.__balance

    def show_history(self):
        print(f"\nHistoria transakcji dla konta {self.account_number} ({self.owner}):")
        for t in self.history:
            print(t)
        print(f"Aktualne saldo: {self.__balance} PLN\n")

class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, acc_num, owner):
        new_account = Account(acc_num, owner)
        self.accounts[acc_num] = new_account
        return new_account

    def transfer(self, from_acc_num, to_acc_num, amount):
        if from_acc_num in self.accounts and to_acc_num in self.accounts:
            if self.accounts[from_acc_num].withdraw(amount):
                self.accounts[to_acc_num].deposit(amount)
                print(f"Przelew {amount} PLN zrealizowany.")
            else:
                print("Przelew odrzucony.")
        else:
            print("Nie znaleziono kont.")

# Testowanie systemu
bank = Bank()
a1 = bank.create_account("101", "Jan Kowalski")
a2 = bank.create_account("202", "Anna Nowak")

a1.deposit(1000)
bank.transfer("101", "202", 400)

a1.show_history()
a2.show_history()
import json
import random
import string
from pathlib import Path


#  Helper Functions

def generate_account_number():
    alpha = random.choices(string.ascii_uppercase, k=3)
    num = random.choices(string.digits, k=3)
    sp = random.choices("!@#$%^&*", k=1)
    acc = alpha + num + sp
    random.shuffle(acc)
    return "".join(acc)

def load_data(database):
    if Path(database).exists():
        with open(database) as f:
            return json.load(f)
    return []

def save_data(database, data):
    with open(database, "w") as f:
        json.dump(data, f, indent=4)



#  Base Class 

class BankAccount:
    def __init__(self, name, age, email, pin, account_no, balance=0, acc_type="Saving"):
        self.name = name
        self.age = age
        self.email = email
        self.pin = pin
        self.account_no = account_no
        self.balance = balance
        self.acc_type = acc_type  

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount
        print(f"Deposited ₹{amount}. New Balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
            return
        self.balance -= amount
        print(f"Withdrew ₹{amount}. New Balance: ₹{self.balance}")

    def show_details(self):
        print("\n------ ACCOUNT DETAILS ------")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Email      : {self.email}")
        print(f"Account No : {self.account_no}")
        print(f"Account Type : {self.acc_type}")
        print(f"Balance    : ₹{self.balance}")
        print("-----------------------------\n")

    def to_dict(self):
        return {
            "Name": self.name,
            "Age": self.age,
            "Email": self.email,
            "Pin": self.pin,
            "AccountNo": self.account_no,
            "Balance": self.balance,
            "AccountType": self.acc_type
        }



#  Saving Account

class SavingAccount(BankAccount):
    MIN_BALANCE = 500
    WITHDRAW_LIMIT = 10000
    INTEREST_RATE = 0.04

    def withdraw(self, amount):
        if amount > self.WITHDRAW_LIMIT:
            print(f"Withdraw limit is ₹{self.WITHDRAW_LIMIT}.")
            return
        if self.balance - amount < self.MIN_BALANCE:
            print("Savings account must maintain ₹500 minimum balance.")
            return

        super().withdraw(amount)

    def add_interest(self):
        interest = self.balance * self.INTEREST_RATE
        self.balance += interest



#  Current Account

class CurrentAccount(BankAccount):
    WITHDRAW_LIMIT = 50000
    OVERDRAFT_LIMIT = -20000

    def withdraw(self, amount):
        if amount > self.WITHDRAW_LIMIT:
            print(f"Current account withdraw limit is ₹{self.WITHDRAW_LIMIT}.")
            return
        if self.balance - amount < self.OVERDRAFT_LIMIT:
            print("Overdraft limit exceeded (-₹20,000).")
            return

        super().withdraw(amount)



#  Bank Manager

class BankSystem:
    database = "data.json"

    def __init__(self):
        self.data = load_data(self.database)

    def save(self):
        save_data(self.database, self.data)

    def create_account(self):
        print("\nCreate Account:")
        print("1. Saving Account")
        print("2. Current Account")
        choice = input("Enter choice: ")

        acc_type = "Saving" if choice == "1" else "Current"

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        email = input("Enter email: ")
        pin = input("Enter 4-digit PIN: ")

        if age < 18 or len(pin) != 4:
            print("Cannot create account.")
            return

        acc_no = generate_account_number()

        if acc_type == "Saving":
            acc = SavingAccount(name, age, email, pin, acc_no)
        else:
            acc = CurrentAccount(name, age, email, pin, acc_no)

        self.data.append(acc.to_dict())
        self.save()

        print("\n Account created successfully!")
        acc.show_details()

    def find_user(self, acc_no, pin):
        for user in self.data:
            if user["AccountNo"] == acc_no and user["Pin"] == pin:
                return user
        return None

    def deposit_money(self):
        acc = input("Enter your account number: ")
        pin = input("Enter PIN: ")

        user = self.find_user(acc, pin)
        if not user:
            print("User not found.")
            return

        amount = int(input("Enter deposit amount: "))
        user["Balance"] += amount

        self.save()
        print("Amount deposited successfully!")

    def withdraw_money(self):
        acc = input("Enter your account number: ")
        pin = input("Enter PIN: ")

        user = self.find_user(acc, pin)
        if not user:
            print("User not found.")
            return

        amount = int(input("Enter withdrawal amount: "))

        
        if user["AccountType"] == "Saving":
            acc_obj = SavingAccount(**user)
        else:
            acc_obj = CurrentAccount(**user)

        acc_obj.withdraw(amount)

        
        updated = acc_obj.to_dict()
        idx = self.data.index(user)
        self.data[idx] = updated

        self.save()

    def show_details(self):
        acc = input("Enter account number: ")
        pin = input("Enter PIN: ")

        user = self.find_user(acc, pin)
        if not user:
            print("User not found.")
            return

        if user["AccountType"] == "Saving":
            acc_obj = SavingAccount(**user)
        else:
            acc_obj = CurrentAccount(**user)

        acc_obj.show_details()

    def update_details(self):
        acc = input("Enter account number: ")
        pin = input("Enter PIN: ")

        user = self.find_user(acc, pin)
        if not user:
            print("User not found.")
            return

        print("\nLeave blank to skip changing.")
        new_name = input("New name: ") or user["Name"]
        new_email = input("New email: ") or user["Email"]
        new_pin = input("New PIN: ") or user["Pin"]

        user["Name"] = new_name
        user["Email"] = new_email
        user["Pin"] = new_pin

        self.save()
        print("Details updated successfully!")

    def delete_account(self):
        acc = input("Enter account number: ")
        pin = input("Enter PIN: ")

        user = self.find_user(acc, pin)
        if not user:
            print("User not found.")
            return

        ch = input("Are you sure? (Y/N): ")
        if ch.lower() == 'y':
            self.data.remove(user)
            self.save()
            print("Account deleted successfully!")
        else:
            print("Deletion cancelled.")



#  Menu System

bank = BankSystem()

while True:
    print("\n------ BANK MENU ------")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Show Details")
    print("5. Update Details")
    print("6. Delete Account")
    print("7. Exit")

    choice = input("Enter option: ")

    if choice == "1":
        bank.create_account()
    elif choice == "2":
        bank.deposit_money()
    elif choice == "3":
        bank.withdraw_money()
    elif choice == "4":
        bank.show_details()
    elif choice == "5":
        bank.update_details()
    elif choice == "6":
        bank.delete_account()
    elif choice == "7":
        break
    else:
        print("Invalid choice!")

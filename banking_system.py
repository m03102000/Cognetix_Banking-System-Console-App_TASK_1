import json
import os

FILE_NAME = "account.json"

# Create file with default balance if not exists
def create_account_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump({"balance": 0}, f)

# Read current balance
def get_balance():
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    return data["balance"]

# Update balance
def update_balance(new_balance):
    with open(FILE_NAME, "w") as f:
        json.dump({"balance": new_balance}, f)

# Deposit money
def deposit():
    amount = float(input("Enter amount to deposit: "))
    if amount <= 0:
        print("Invalid amount.")
        return
    balance = get_balance()
    balance += amount
    update_balance(balance)
    print(f"✅ Deposited ₹{amount}. New Balance: ₹{balance}")

# Withdraw money
def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    balance = get_balance()

    if amount <= 0:
        print("Invalid amount.")
        return
    if amount > balance:
        print("❌ Withdrawal failed: Insufficient balance.")
        return

    balance -= amount
    update_balance(balance)
    print(f"✅ Withdrawn ₹{amount}. New Balance: ₹{balance}")

# Check balance
def check_balance():
    balance = get_balance()
    print(f"💰 Current Balance: ₹{balance}")

# Menu Loop
def main():
    create_account_file()
    
    while True:
        print("\n========== BANKING SYSTEM ==========")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        print("====================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            deposit()
        elif choice == "2":
            withdraw()
        elif choice == "3":
            check_balance()
        elif choice == "4":
            print("Thank you for using the Banking System!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.")

# Run the program
if __name__ == "__main__":
    main()

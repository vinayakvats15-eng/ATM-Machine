from data import balance, transactions
from utils import get_amount

def display_balance():
    global balance
    print("💰 Current Balance:", balance)

def deposit():
    global balance
    amount = get_amount("💵 Enter amount to deposit: ")
    balance += amount
    transactions.append(f"💵 Deposited: {amount}")
    print("✅ Deposit successful!")

def withdraw():
    global balance
    amount = get_amount("💸 Enter amount to withdraw: ")
    
    if balance >= amount:
        balance -= amount
        transactions.append(f"💸 Withdrawn: {amount}")
        print("✅ Withdrawal successful!")
    else:
        print("❌ Insufficient balance!")

def show_statement():
    print("\n📜 --- Transaction Statement ---")
    
    if len(transactions) == 0:
        print("⚠️ No transactions yet!")
    else:
        for t in transactions:
            print(t)
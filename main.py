from operations import display_balance, deposit, withdraw, show_statement
from data import PIN
from utils import get_choice, get_pin  # Import safe input functions

# PIN system 🔐
attempts = 3

while attempts > 0:
    entered_pin = get_pin("🔐 Enter your ATM PIN: ")  # Safe input

    if entered_pin == PIN:
        print("✅ Access Granted!\n")
        break
    else:
        attempts -= 1
        print(f"❌ Wrong PIN! Attempts left: {attempts}")

if attempts == 0:
    print("🚫 Card Blocked!")
else:
    while True:
        print("\n🏧 --- ATM Simulation ---")
        print("1️⃣ Display Balance")
        print("2️⃣ Deposit Money")
        print("3️⃣ Withdraw Money")
        print("4️⃣ Statement")
        print("5️⃣ Exit")

        choice = get_choice("👉 Enter your choice: ")  # Safe input

        if choice == '1':
            display_balance()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            show_statement()
        elif choice == '5':
            print("🙏 Thank you for using ATM!")
            break
        else:
            print("⚠️ Invalid choice!")
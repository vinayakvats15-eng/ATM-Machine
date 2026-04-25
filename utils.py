# utils.py

# Function to safely take float input 💡
def get_amount(message):
    while True:  # Loop until correct input
        try:
            value = float(input(message))  # Try converting to float
            if value <= 0:  # Check if amount is positive
                print("⚠️ Enter a positive amount!")
            else:
                return value  # Return valid amount
        except ValueError:  # If user enters wrong input
            print("❌ Invalid input! Please enter a number.")


# Function to safely take menu choice 💡
def get_choice(message):
    return input(message).strip()  # Remove extra spaces


# Function to safely take PIN input 🔐
def get_pin(message):
    return input(message).strip()  # Take PIN as string
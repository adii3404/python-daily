def atm():
    balance = 10000.0  # Initial account balance
    pin = "1234"       # Default PIN

    print("===== Welcome to Python ATM =====")
    entered_pin = input("Enter your 4-digit PIN: ")

    if entered_pin != pin:
        print("Incorrect PIN. Access denied.")
        return

    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            print(f"Your current balance is: ₹{balance:.2f}")

        elif choice == '2':
            amount = float(input("Enter amount to deposit: ₹"))
            if amount > 0:
                balance += amount
                print(f"₹{amount:.2f} deposited successfully.")
                print(f"Updated balance: ₹{balance:.2f}")
            else:
                print("Invalid amount. Please enter a positive value.")

        elif choice == '3':
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                print("Invalid amount. Please enter a positive value.")
            elif amount > balance:
                print("Insufficient balance!")
            else:
                balance -= amount
                print(f"Please collect your cash: ₹{amount:.2f}")
                print(f"Remaining balance: ₹{balance:.2f}")

        elif choice == '4':
            old_pin = input("Enter current PIN: ")
            if old_pin == pin:
                new_pin = input("Enter new 4-digit PIN: ")
                if len(new_pin) == 4 and new_pin.isdigit():
                    pin = new_pin
                    print("PIN changed successfully!")
                else:
                    print("Invalid PIN format. PIN must be 4 digits.")
            else:
                print("Incorrect current PIN.")

        elif choice == '5':
            print("Thank you for using Python ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 5.")

# Run the ATM program
if __name__ == "__main__":
    atm()
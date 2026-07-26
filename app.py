# ATM Simulator - Basic Version

pin="1234"  # Predefined PIN for the ATM
balance=1000  # Initial balance

user_pin = input("Enter your PIN: ")  # Prompt user for PIN

if user_pin == pin:
    print("PIN accepted.")
    # Continue with ATM operations
    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            print(f"Your current balance is: ${balance}")
        elif choice == '2':
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print(f"${amount} withdrawn. New balance: ${balance}")
            else:
                print("Insufficient funds.")
        elif choice == '3':
            amount = int(input("Enter amount to deposit: "))
            balance += amount
            print(f"${amount} deposited. New balance: ${balance}")
        elif choice == '4':
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

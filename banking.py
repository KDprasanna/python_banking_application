balance = 5000


def check_balance():
    print("\nYour current balance is: Rs.", balance)


def deposit():
    global balance

    try:
        amount = float(input("Enter deposit amount: Rs. "))

        if amount > 0:
            balance += amount
            print("Amount deposited successfully!")
            print("Updated balance: Rs.", balance)
        else:
            print("Please enter an amount greater than zero.")

    except ValueError:
        print("Invalid input! Please enter a number.")


def withdraw():
    global balance

    try:
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Please enter an amount greater than zero.")

        elif amount <= balance:
            balance -= amount
            print("Please collect your cash.")
            print("Withdrawal successful!")
            print("Remaining balance: Rs.", balance)

        else:
            print("Insufficient balance!")

    except ValueError:
        print("Invalid input! Please enter a number.")


def main():
    print("================================")
    print("   WELCOME TO NOVABANK SOLUTIONS")
    print("================================")

    while True:
        print("\n------ BANKING MENU ------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("\nThank you for using NovaBank!")
            print("Have a nice day!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


main()
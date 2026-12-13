
# ==========================================
#       AUTOMATED ATM TRANSACTION SIMULATOR
# ==========================================

print("=" * 45)
print("       WELCOME TO PYTHON ATM")
print("=" * 45)

# Account details
balance = 10000.00
pin = "1234"

# ATM limits
max_attempts = 3
withdrawal_limit = 20000.00
total_withdrawn = 0.00

# Transaction history
transactions = []

# Function to record transactions
def record_transaction(transaction_type, amount, details=""):
    transactions.append({
        "type": transaction_type,
        "amount": amount,
        "details": details
    })

# Function to print receipt
def print_receipt(transaction_type, amount):
    print("\n========== TRANSACTION RECEIPT ==========")
    print("Transaction Type :", transaction_type)
    print("Transaction Amount: Rs.", format(amount, ".2f"))
    print("Available Balance : Rs.", format(balance, ".2f"))
    print("=========================================")


# ==========================================
#             PIN AUTHENTICATION
# ==========================================

attempts = 0
authenticated = False

while attempts < max_attempts:

    entered_pin = input("\nEnter your 4-digit ATM PIN: ")

    if entered_pin == pin:
        print("\nLogin Successful!")
        authenticated = True
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        if remaining > 0:
            print("Incorrect PIN!")
            print("Attempts remaining:", remaining)
        else:
            print("\nATM CARD BLOCKED!")
            print("Too many incorrect attempts.")

# ==========================================
#              ATM MAIN MENU
# ==========================================

if authenticated:

    while True:

        print("\n" + "=" * 40)
        print("             ATM MAIN MENU")
        print("=" * 40)

        print("1. Withdraw Money")
        print("2. Deposit Money")
        print("3. Check Balance")
        print("4. Mini Statement")
        print("5. Money Transfer")
        print("6. Change PIN")
        print("7. Exit")

        print("=" * 40)

        choice = input("Enter your choice (1-7): ")

        # ----------------------------------
        # 1. WITHDRAW MONEY
        # ----------------------------------

        if choice == "1":

            print("\n--- CASH WITHDRAWAL ---")

            try:
                amount = float(input("Enter withdrawal amount: Rs."))

                if amount > 0:

                    if amount <= balance:

                        if total_withdrawn + amount <= withdrawal_limit:

                            balance -= amount
                            total_withdrawn += amount

                            record_transaction(
                                "Withdrawal", amount
                            )

                            print("\nWithdrawal Successful!")
                            print_receipt("Withdrawal", amount)

                        else:
                            print("Daily withdrawal limit exceeded!")
                            print("Remaining limit: Rs.",
                                  withdrawal_limit - total_withdrawn)

                    else:
                        print("Insufficient account balance!")

                else:
                    print("Amount must be greater than zero!")

            except ValueError:
                print("Invalid input! Enter a numerical amount.")

        # ----------------------------------
        # 2. DEPOSIT MONEY
        # ----------------------------------

        elif choice == "2":

            print("\n--- CASH DEPOSIT ---")

            try:
                amount = float(input("Enter deposit amount: Rs."))

                if amount > 0:

                    balance += amount

                    record_transaction("Deposit", amount)

                    print("\nDeposit Successful!")
                    print_receipt("Deposit", amount)

                else:
                    print("Amount must be greater than zero!")

            except ValueError:
                print("Invalid input! Enter a numerical amount.")

        # ----------------------------------
        # 3. CHECK BALANCE
        # ----------------------------------

        elif choice == "3":

            print("\n--- ACCOUNT BALANCE ---")
            print("Current Balance: Rs.", format(balance, ".2f"))

        # ----------------------------------
        # 4. MINI STATEMENT
        # ----------------------------------

        elif choice == "4":

            print("\n--- MINI STATEMENT ---")

            if len(transactions) == 0:

                print("No transactions available.")

            else:

                print("Last 5 Transactions:\n")

                for transaction in transactions[-5:]:

                    print("Type:", transaction["type"])
                    print("Amount: Rs.",
                          format(transaction["amount"], ".2f"))

                    if transaction["details"]:
                        print("Details:", transaction["details"])

                    print("-" * 30)

                print("Available Balance: Rs.",
                      format(balance, ".2f"))

        # ----------------------------------
        # 5. MONEY TRANSFER
        # ----------------------------------

        elif choice == "5":

            print("\n--- MONEY TRANSFER ---")

            account_number = input(
                "Enter receiver's 10-digit account number: "
            )

            if account_number.isdigit() and len(account_number) == 10:

                try:
                    amount = float(input("Enter transfer amount: Rs."))

                    if amount > 0:

                        if amount <= balance:

                            balance -= amount

                            details = "To Account: " + account_number

                            record_transaction(
                                "Money Transfer", amount, details
                            )

                            print("\nTransfer Successful!")
                            print("Receiver Account:", account_number)
                            print_receipt("Money Transfer", amount)

                        else:
                            print("Insufficient balance!")

                    else:
                        print("Enter a valid positive amount!")

                except ValueError:
                    print("Invalid amount! Please enter a number.")

            else:
                print("Invalid account number!")
                print("Account number must contain 10 digits.")

        # ----------------------------------
        # 6. CHANGE ATM PIN
        # ----------------------------------

        elif choice == "6":

            print("\n--- CHANGE ATM PIN ---")

            old_pin = input("Enter your current PIN: ")

            if old_pin == pin:

                new_pin = input("Enter your new 4-digit PIN: ")

                if new_pin.isdigit() and len(new_pin) == 4:

                    confirm_pin = input("Confirm your new PIN: ")

                    if new_pin == confirm_pin:

                        if new_pin != pin:

                            pin = new_pin
                            print("PIN changed successfully!")

                        else:
                            print("New PIN must be different from old PIN.")

                    else:
                        print("PIN confirmation does not match!")

                else:
                    print("PIN must contain exactly 4 digits!")

            else:
                print("Incorrect current PIN!")

        # ----------------------------------
        # 7. EXIT
        # ----------------------------------

        elif choice == "7":

            confirm = input(
                "Are you sure you want to exit? (yes/no): "
            ).lower()

            if confirm == "yes":

                print("\nThank you for using Python ATM!")
                print("Have a nice day!")

                break

            elif confirm == "no":

                print("Returning to ATM menu...")

            else:
                print("Invalid confirmation!")

        # ----------------------------------
        # INVALID MENU CHOICE
        # ----------------------------------

        else:

            print("\nInvalid choice!")
            print("Please select a number between 1 and 7.")

# ==========================================
#              PROGRAM TERMINATION
# ==========================================

print("\nATM SESSION TERMINATED.")

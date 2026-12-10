# # Define a custom exception class
# class CustomError(Exception):
#     def __init__(self, message):
#         self.message = message
#         super().__init__(self.message)


# # Function to check value
# def check_value(x):
#     if x < 0:
#         raise CustomError("Number should be non-negative.")
#     elif x > 100:
#         raise CustomError("Number is too large.")
#     return x


# # Example usage
# try:
#     num = int(input("Enter a number (0-100): "))
#     result = check_value(num)
#     print("Valid number entered:", result)

# except CustomError as ce:
#     print("CustomError occurred:", ce.message)

# except ValueError:
#     print("Invalid input. Please enter a valid number.")



# Custom Exceptions

class BankError(Exception):
    pass

class InsufficientFundsError(BankError):
    pass

class InvalidAccountError(BankError):
    pass

class AccountNotFoundError(BankError):
    pass

class AccountAlreadyExistsError(BankError):
    pass

class InvalidAmountError(BankError):
    pass


# Bank Class

class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, acc, amt):

        if acc in self.accounts:
            raise AccountAlreadyExistsError("Account already exists")

        if not acc:
            raise InvalidAccountError("Invalid account number")

        if amt < 0:
            raise InvalidAmountError("Invalid amount")

        self.accounts[acc] = amt
        print("Account created successfully!")

    def deposit(self, account_number, amount):

        if account_number not in self.accounts:
            raise AccountNotFoundError("Account not found")

        if amount <= 0:
            raise InvalidAmountError("Invalid deposit amount")

        self.accounts[account_number] += amount
        print("Money deposited successfully!")

    def withdraw(self, account_number, amount):

        if account_number not in self.accounts:
            raise AccountNotFoundError("Account not found")

        if amount <= 0:
            raise InvalidAmountError("Invalid withdrawal amount")

        if amount > self.accounts[account_number]:
            raise InsufficientFundsError("Insufficient balance")

        self.accounts[account_number] -= amount
        print("Money withdrawn successfully!")

    def get_balance(self, account_number):

        if account_number not in self.accounts:
            raise AccountNotFoundError("Account not found")

        return self.accounts[account_number]


# Main Program

bank = Bank()

while True:
    print("\nBanking System Menu:")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("choose option: ").strip()

    if choice == "5":
        print("thank you ! goodbye")
        break

    try:
        if choice == "1":
            name = input("Enter your name: ").strip()
            acc = input("Enter account number: ").strip()
            amt = float(input("Enter initial deposit amount: "))
            bank.create_account(acc, amt)

        elif choice == "2":
            account_number = input("Enter account number: ").strip()
            amount = float(input("Enter amount to deposit: "))
            bank.deposit(account_number, amount)

        elif choice == "3":
            account_number = input("Enter account number: ").strip()
            amount = float(input("Enter amount to withdraw: "))
            bank.withdraw(account_number, amount)

        elif choice == "4":
            account_number = input("Enter account number: ").strip()
            print("Balance:", bank.get_balance(account_number))

        else:
            print("Invalid option. Please try again.")

    except ValueError:
        print("Error: Please enter a valid amount.")

    except InsufficientFundsError as e:
        print("Error:", e)

    except (
        InvalidAccountError,
        AccountNotFoundError,
        AccountAlreadyExistsError,
        InvalidAmountError,
        BankError
    ) as e:
        print("Error:", e)

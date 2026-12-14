
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._balance = 0
        self._history = []

        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    def deposite(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")


    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposite(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


# ==========================================
#                 MAIN FUNCTION
# ==========================================

def main():

    print("===== Bank Account Management System =====")

    print("\n--- Account Creation ---")

    account = BankAccount("Ali", 5000)

    print(account)

    print("\n--- Deposit and Withdraw ---")

    try:
        account.deposite(2000)
        account.withdraw(1000)

        print("Current Balance:", account.balance)
        print("Transaction History:", account.history)
        print("Number of Transactions:", len(account))

    except ValueError as error:
        print("Error:", error)

    print("\n--- Negative Balance Test ---")

    try:
        account.balance = -500

    except ValueError as error:
        print("Error:", error)

    print("\n--- Second Account ---")

    acc2 = BankAccount("Reza", 3000)

    print(acc2)

    print("\n--- Comparison Tests ---")

    print("account == acc2:", account == acc2)
    print("account > acc2:", account > acc2)

    print("\n--- Addition Test ---")

    acc3 = account + acc2

    print("New Account:", acc3)

    print("\n--- In-place Addition Test ---")

    account += 1000

    print("Balance after += 1000:", account.balance)

    print("\n--- Close Account Test ---")

    account.close_account()

    print("Account Active:", account.is_active)

    try:
        account.deposite(500)

    except ValueError as error:
        print("Error:", error)

    print("\n--- Type Conversion Tests ---")

    print("Float Balance:", float(account))

    if account:
        print("Account is active and has balance.")

    else:
        print("Account is inactive or has no balance.")

    print("\n--- Final Transaction History ---")

    print("History:", account.history)
    print("Transaction Count:", len(account))

    if len(account) > 0:
        print("First Transaction:", account[0])


if __name__ == "__main__":
    main()

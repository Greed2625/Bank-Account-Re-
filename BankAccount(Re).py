class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._history = []
        self.is_active = True
        self.balance = balance          # goes through the setter

    # ---------- Phase 1: balance property ----------
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is closed")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    # ---------- Phase 1: deposit / withdraw ----------
    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")
        self.balance = self.balance + amount
        self._history.append("Deposit: " + str(amount))

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number")
        if amount <= 0:
            raise ValueError("Withdraw amount must be greater than zero")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance = self.balance - amount
        self._history.append("Withdraw: " + str(amount))

    # ---------- Phase 2: history ----------
    @property
    def history(self):
        return self._history.copy()     # a copy, so outside code can't change the real list

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # ---------- Phase 3: string representation ----------
    def __str__(self):
        return "Account " + str(self.owner) + " | Balance: " + str(self.balance) + " Toman"

    def __repr__(self):
        return "BankAccount('" + str(self.owner) + "', " + str(self.balance) + ")"

    # ---------- Phase 3: comparison ----------
    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    # ---------- Phase 3: math operators ----------
    def __add__(self, other):
        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # ---------- Phase 4: active / closed ----------
    def close_account(self):
        self.is_active = False

    # ---------- Phase 4: type conversion and truth value ----------
    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if not self.is_active:
            return False
        if self.balance == 0:
            return False
        return True


def main():
    # 1. create account and show info
    print("--- 1. Create account ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    # 2. operations and history
    print()
    print("--- 2. Operations and history ---")
    account.deposit(2000)
    account.withdraw(1000)
    print("History:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    # 3. validation test
    print()
    print("--- 3. Validation ---")
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    # 4. second account
    print()
    print("--- 4. Second account ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    # 5. comparison
    print()
    print("--- 5. Comparison ---")
    print("account == acc2:", account == acc2)
    print("account > acc2:", account > acc2)

    # 6. addition
    print()
    print("--- 6. Addition ---")
    acc3 = account + acc2
    print(acc3)
    account += 1000
    print("After += 1000:", account)
    print("History:", account.history)

    # 7. close account
    print()
    print("--- 7. Close account ---")
    account.close_account()
    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    # 8. conversion and truth value
    print()
    print("--- 8. Type conversion and truth value ---")
    print("float(account):", float(account))

    if account:
        print("Account is active and has balance")
    else:
        print("Account is inactive or has no balance")

    if acc2:
        print("acc2 is active and has balance")
    else:
        print("acc2 is inactive or has no balance")


main()
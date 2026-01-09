class BankAccount:
    counter = 0
    
    def __init__ (
        self,
        id: int | str,
        owner: str,
        balance: int | float = 0
    ):
        self.validate_balance(balance)
        self.balance = balance
        self.owner = owner
        self.id = id
        self.after_account_create()

    @classmethod
    def after_account_create(cls) -> None:
        cls.counter += 1

    @classmethod
    def get_accounts_created(cls) -> int:
        return cls.counter
        
    @staticmethod
    def validate_balance(balance) -> None:
        if balance < 0:
            raise ValueError('incorrect amount')

    def deposit(self, amount: int) -> None:
        self.balance += amount 

    def withdraw(self, amount: int) -> None:
        if self.balance < amount:
            raise ValueError('incorrect amount')
        self.balance -= amount

    def transfer_to(self, other_account, amount: int) -> None:
        if self.balance < amount:
            raise ValueError('incorrect amount')
        self.balance -= amount
        other_account.balance += amount

    def info(self) -> str:
        return f"id: {self.id}\towner: {self.owner}\tbalance: {self.balance}$"

acc1 = BankAccount(id=1, owner = 'a', balance=200)
acc2 = BankAccount(id=2, owner = 'b', balance=100)
acc3 = BankAccount(id=3, owner = 'c',)

print("#"*22)
print("base values\n")
print(acc1.info())
print(acc2.info())
print(acc3.info())
print("#"*22)
print("\n"*2)


print("#"*22)
print("test accounts counter\n")
print(acc3.get_accounts_created())
print("#"*22)
print("\n"*2)


print("#"*22)
print("test wrong transfer\n")
try:
    acc3.transfer_to(acc1, 200)
    print('logic error')
except ValueError:
    print('logic ok')
print(acc1.info())
print(acc2.info())
print(acc3.info())
print("#"*22)
print("\n"*2)



print("#"*22)
print("test wrong withdraw\n")
try:
    acc3.withdraw(200)
    print('logic error')
except ValueError:
    print('logic ok')
print(acc1.info())
print(acc2.info())
print(acc3.info())
print("#"*22)
print("\n"*2)


acc1.transfer_to(acc3,200)
print(acc1.info())
print(acc2.info())
print(acc3.info())

# Databricks notebook source
# DBTITLE 1,Section 16: Polymorphism Abstraction Encapsulation
# MAGIC %md
# MAGIC ## 📌 16. Polymorphism, Abstraction & Encapsulation

# COMMAND ----------

# MAGIC %md
# MAGIC # OOP Pillars — Polymorphism, Abstraction & Encapsulation
# MAGIC
# MAGIC The four pillars of Object-Oriented Programming are:
# MAGIC ┌─────────────────┬──────────────────────────────────────────────────┐
# MAGIC │ Pillar          │ Meaning                                          │
# MAGIC ├─────────────────┼──────────────────────────────────────────────────┤
# MAGIC │ Encapsulation   │ Bundle data + methods, restrict direct access    │
# MAGIC │ Abstraction     │ Hide complexity, expose only what is needed      │
# MAGIC │ Inheritance     │ Child class reuses parent class code             │
# MAGIC │ Polymorphism    │ Same method name, different behavior per class   │
# MAGIC └─────────────────┴──────────────────────────────────────────────────┘

# COMMAND ----------

# MAGIC %md
# MAGIC # Part 3 — Polymorphism
# MAGIC
# MAGIC **Polymorphism** means **"many forms"** — the same method name
# MAGIC behaves differently depending on which class or object is calling it.
# MAGIC
# MAGIC ### Types of Polymorphism in Python
# MAGIC - Method Overriding    → Child class redefines a parent class method
# MAGIC - Operator Overloading → Same operator behaves differently for different types
# MAGIC - Method Overloading   → Python handles via default arguments (no true overloading)

# COMMAND ----------

class Father:
    def house(self):
        print("Father house")
    def house_color(self):
        print("Red Colour")
class Mom:
    def shop(self):
        print("Mom shop")

class Daughther(Father, Mom):
    def market(self):
        print("Daughter market")
    def house_color(self):
        print("Daughther put new colour as Yellow")

d = Daughther()
d.house()
d.house_color()
d.market()
d.shop()



# COMMAND ----------

# MAGIC %md
# MAGIC # Part 1 — Encapsulation
# MAGIC
# MAGIC **Encapsulation** means:
# MAGIC - Bundling **data (attributes)** and **behavior (methods)** into a single class
# MAGIC - **Restricting direct access** to internal data
# MAGIC - Exposing data only through **controlled methods (getters/setters)**
# MAGIC
# MAGIC ### Think of it like a Capsule 💊
# MAGIC Outside world sees only:  deposit(), withdraw(), get_balance()
# MAGIC Inside is hidden:         _balance, _pin, _transaction_log
# MAGIC
# MAGIC
# MAGIC - self.name       → Public    → accessible from anywhere
# MAGIC - self._name      → Protected → accessible within class and subclasses
# MAGIC - self.__name     → Private   → accessible only within the class (name mangled)

# COMMAND ----------

# ══════════════════════════════════════════════════════════════════
# ENCAPSULATION — Part 1: Access Modifiers
# ══════════════════════════════════════════════════════════════════

class Employee:

    company = "TechCorp"        # Class variable (public)

    def __init__(self, name, age, salary, password):
        self.name      = name        # Public    — anyone can access
        self._age      = age         # Protected — internal use only (convention)
        self.__salary  = salary      # Private   — class only (name mangled)
        self.__password = password   # Private   — highly restricted

    def display(self):
        # All attributes accessible INSIDE the class
        print(f"  Name     : {self.name}")
        print(f"  Age      : {self._age}")
        print(f"  Salary   : {self.__salary}")

    def verify_password(self, pwd):
        return self.__password == pwd

# ── Creating object ───────────────────────────────────────────────
emp = Employee("Alice", 28, 85000, "secret123")

# ── Public — freely accessible ────────────────────────────────────
print("Public access:")
print(f"  emp.name   = {emp.name}")        # ✅ Works fine
emp.name = "Alice Smith"                    # ✅ Can modify
print(f"  emp.name   = {emp.name}")

# ── Protected — accessible but discouraged from outside ───────────
print("\nProtected access:")
print(f"  emp._age   = {emp._age}")        # ⚠️  Works but bad practice
emp._age = 29                              # ⚠️  Modifiable but discouraged

# ── Private — NOT directly accessible from outside ────────────────
print("\nPrivate access:")
try:
    print(emp.__salary)                    # ❌ AttributeError
except AttributeError as e:
    print(f"  Direct access error: {e}")

# ── Name Mangling — Python renames __salary to _Employee__salary ──
print(f"  Via mangling: {emp._Employee__salary}")  # ⚠️ Works but never do this

# ── Correct way — use class methods ──────────────────────────────
emp.display()
print(f"\n  Password correct: {emp.verify_password('secret123')}")
print(f"  Password correct: {emp.verify_password('wrong')}")


#Bad practise to extract the password to outside world
pwd = emp._Employee__password
print(f"  pwd = {pwd}")

if pwd == 'secret123':
    print("Correct")
else:
    print("Wrong")

# COMMAND ----------

class Parent:
    def public_method(self):
        print("Public Method")

    def _protected_method(self):
        print("Protected Method")

    def __private_method(self):
        print("Private Method")

    def access_from_same_class(self):
        print("Inside the Parent class")
        self.public_method()
        self._protected_method()
        self.__private_method()

class Child(Parent):
    def access_from_child_class(self):
        print("Inside the Child class")
        self.public_method()
        self._protected_method()
        try:
            self._Parent__private_method() #Name mangling
        except AttributeError as e:
            print(f"  ❌ AttributeError: {e}")

child = Child()
child.access_from_same_class()
print("==========================")
child.access_from_child_class()

# COMMAND ----------

# ══════════════════════════════════════════════════════════════════
# ENCAPSULATION — Part 2: Getters & Setters with @property
# ══════════════════════════════════════════════════════════════════

class BankAccount:

    def __init__(self, holder, account_no, balance, pin):
        self.holder         = holder
        self.__account_no   = account_no
        self.__balance      = balance
        self.__pin          = pin
        self.__is_locked    = False
        self.__failed_attempts = 0
        self.__transactions = []

    # ── @property → Getter (read-only access) ─────────────────────
    @property
    def balance(self):
        """Read balance safely — no direct modification allowed."""
        return self.__balance

    @property
    def account_no(self):
        """Return masked account number for security."""
        return "XXXX-XXXX-" + self.__account_no[-4:]

    @property
    def is_locked(self):
        return self.__is_locked

    # ── @setter → Controlled write access with validation ─────────
    @property
    def pin(self):
        return "**Hidden**"          # never expose real PIN

    @pin.setter
    def pin(self, new_pin):
        if not isinstance(new_pin, str) or len(new_pin) != 4:
            print("  ❌ PIN must be a 4-digit string.")
            return
        if not new_pin.isdigit():
            print("  ❌ PIN must contain digits only.")
            return
        self.__pin = new_pin
        print("  ✅ PIN updated successfully.")

    # ── @deleter → Control deletion ───────────────────────────────
    @balance.deleter
    def balance(self):
        print("  ❌ Balance cannot be deleted!")

    # ── Private helper method ─────────────────────────────────────
    def __verify_pin(self, pin):
        """Private method — only used internally."""
        if self.__is_locked:
            print("  ❌ Account is locked. Contact support.")
            return False
        if self.__pin == pin:
            self.__failed_attempts = 0
            return True
        else:
            self.__failed_attempts += 1
            remaining = 3 - self.__failed_attempts
            print(f"  ❌ Incorrect PIN. {remaining} attempts left.")
            if self.__failed_attempts >= 3:
                self.__is_locked = True
                print("  🔒 Account LOCKED after 3 failed attempts!")
            return False

    def __record(self, txn_type, amount):
        self.__transactions.append({
            "type": txn_type, "amount": amount,
            "balance": self.__balance
        })

    # ── Public interface methods ───────────────────────────────────
    def deposit(self, amount, pin):
        if not self.__verify_pin(pin):
            return
        if amount <= 0:
            print("  ❌ Amount must be positive.")
            return
        self.__balance += amount
        self.__record("CREDIT", amount)
        print(f"  ✅ Deposited: {amount:,.2f} | Balance: {self.__balance:,.2f}")

    def withdraw(self, amount, pin):
        if not self.__verify_pin(pin):
            return
        if amount <= 0:
            print("  ❌ Amount must be positive.")
            return
        if amount > self.__balance:
            print(f"  ❌ Insufficient! Available: {self.__balance:,.2f}")
            return
        self.__balance -= amount
        self.__record("DEBIT", amount)
        print(f"  ✅ Withdrawn: {amount:,.2f} | Balance: {self.__balance:,.2f}")

    def get_statement(self):
        print(f"\n  Account  : {self.account_no}")   # masked
        print(f"  Holder   : {self.holder}")
        print(f"  Balance  : {self.__balance:,.2f}")
        print(f"  Locked   : {self.__is_locked}")
        print(f"  {'─'*42}")
        for t in self.__transactions:
            print(f"  {t['type']:<8} {t['amount']:>10,.2f} "
                  f"Balance: {t['balance']:>12,.2f}")


# ── Demonstration ─────────────────────────────────────────────────
acc = BankAccount("Alice", "9876543210", 50000, "1234")

print("── Read via @property ───────────────────────────────────")
print(f"  Balance    : {acc.balance}")         # @property getter
print(f"  Account No : {acc.account_no}")      # masked via getter
print(f"  PIN        : {acc.pin}")             # hidden via getter

print("\n── Transactions with PIN verification ───────────────────")
acc.deposit(10000, "1234")                     # ✅ correct PIN
acc.withdraw(5000, "1234")                     # ✅ correct PIN
acc.withdraw(2000, "9999")                     # ❌ wrong PIN
acc.withdraw(2000, "9999")                     # ❌ wrong PIN
acc.withdraw(2000, "9999")                     # ❌ locks account
acc.deposit(1000, "1234")                      # ❌ locked

print("\n── PIN update via @setter ───────────────────────────────")
acc2 = BankAccount("Bob", "1234567890", 20000, "5678")
acc2.pin = "0000"                              # ✅ valid 4-digit
acc2.pin = "abc"                               # ❌ not digits
acc2.pin = "12"                                # ❌ not 4 digits

print("\n── Delete attempt via @deleter ──────────────────────────")
del acc2.balance                               # ❌ prevented

acc2.get_statement()

# COMMAND ----------

# MAGIC %md
# MAGIC # Part 2 — Abstraction
# MAGIC
# MAGIC **Abstraction** means:
# MAGIC - **Hiding complexity** — show only what is relevant to the user
# MAGIC - Exposing a **simple interface** while hiding the internal details
# MAGIC - Defining **what a class MUST do**, without saying how
# MAGIC
# MAGIC ### Real World Analogy
# MAGIC - Car Dashboard  →  You see: Speed, Fuel, RPM
# MAGIC - Car Engine     →  You don't see: Combustion, Pistons, Valves
# MAGIC - TV Remote      →  You press: VOLUME UP
# MAGIC - TV Internals   →  You don't see: Signal processing, Amplifiers
# MAGIC - ATM Machine    →  You see: Enter PIN, Withdraw
# MAGIC - ATM System     →  You don't see: Core banking, Ledger entries

# COMMAND ----------

# DBTITLE 1,Polymorphism Abstraction Encapsulation Examples
from abc import ABC, abstractmethod

# --- Abstraction via ABC ---
class DataSource(ABC):
    """Abstract base class — defines the contract."""
    
    @abstractmethod
    def read(self, path: str) -> list:
        """Must be implemented by subclasses."""
        pass
    
    @abstractmethod
    def write(self, data: list, path: str) -> None:
        pass
    
    def validate(self, data):
        """Concrete method — shared by all subclasses."""
        return len(data) > 0


ds = DataSource()  # ❌ TypeError

class CSVSource(DataSource):
    def read(self, path):
        print(f"Reading CSV from {path}")
        return [{"col1": 1}, {"col1": 2}]
    
    def write(self, data, path):
        print(f"Writing {len(data)} rows to CSV at {path}")


class ParquetSource(DataSource):
    def read(self, path):
        print(f"Reading Parquet from {path}")
        return [{"col1": 1, "col2": "a"}]
    
    def write(self, data, path):
        print(f"Writing {len(data)} rows to Parquet at {path}")


# Polymorphism — same interface, different behaviour
for source in [CSVSource(), ParquetSource()]:
    data = source.read("/data/file")
    print("Valid:", source.validate(data))
    source.write(data, "/output/file")
    print()


# --- Encapsulation & Access Specifiers ---
class SecureConfig:
    def __init__(self, username, password):
        self.username  = username      # public
        self._env      = "prod"        # protected (convention)
        self.__password = password     # private (name mangled)
    
    def get_connection_string(self):
        return f"Server=db;User={self.username};Pwd=***"  # never expose pwd
    
    def _internal_check(self):  # protected method
        return self._env in ("dev", "staging", "prod")

cfg = SecureConfig("admin", "s3cr3t!")
print(cfg.username)
print(cfg._env)              # accessible but signals "hands off"
# print(cfg.__password)     # ❌ AttributeError
print(cfg._SecureConfig__password)  # name-mangled access (avoid in prod!)
print(cfg.get_connection_string())

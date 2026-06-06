# Databricks notebook source
# DBTITLE 1,Section 14: Classes & Objects
# MAGIC %md
# MAGIC ## 📌 14. Classes & Objects

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Classes and Objects
# MAGIC
# MAGIC A **Class** is a blueprint or template for creating objects.
# MAGIC An **Object** is an instance of a class — a real entity created from that blueprint.
# MAGIC
# MAGIC Class  →  Blueprint of a House.
# MAGIC
# MAGIC Object →  Actual House built from that blueprint.
# MAGIC
# MAGIC Class  →  Recipe for a Cake.
# MAGIC
# MAGIC Object →  The actual Cake made using that recipe.
# MAGIC
# MAGIC Class  →  Employee Form Template.
# MAGIC
# MAGIC Object →  Alice's filled-in Employee Form

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why use Classes?
# MAGIC - Bundle **data (attributes)** and **behavior (methods)** together
# MAGIC - Promote **code reusability** — create multiple objects from one class
# MAGIC - Model **real-world entities** naturally
# MAGIC - Makes code **organized, readable, and maintainable**

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Anatomy of a Class
# MAGIC
# MAGIC ```
# MAGIC class ClassName:               ← class keyword + name (PascalCase)
# MAGIC     class_variable = value     ← shared by ALL objects
# MAGIC
# MAGIC     def __init__(self, ...):   ← constructor — runs when object is created
# MAGIC         self.attribute = value ← instance variable — unique to each object
# MAGIC
# MAGIC     def method(self):          ← behaviour of the object
# MAGIC         ...
# MAGIC ```

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. The __init__ Constructor
# MAGIC
# MAGIC `__init__` is a **special method** (also called magic/dunder method)
# MAGIC that runs **automatically** when you create an object.
# MAGIC It initializes the object's attributes.
# MAGIC
# MAGIC ```
# MAGIC emp1 = Employee("Alice", 85000)
# MAGIC          ↓
# MAGIC Python calls Employee.__init__(emp1, "Alice", 85000)
# MAGIC          ↓
# MAGIC self.name   = "Alice"
# MAGIC self.salary = 85000
# MAGIC ```

# COMMAND ----------

# ── Anatomy of a Class ────────────────────────────────────────────

class Employee:

    # ── Class Variable (shared by ALL employees) ──────────────────
    company_name = "TechCorp"
    employee_count = 0

    # ── Constructor (__init__) ────────────────────────────────────
    # Runs automatically every time a new Employee object is created
    def __init__(self, name, department, salary):
        # Instance Variables (unique to EACH employee)
        self.name       = name # emp2.name = "Alice"
        self.department = department# emp2.department = "Engineering"
        self.salary     = salary# emp2.salary = 85000
        self.is_active  = True #emp2.is_active = True

        # Update class variable on each new object
        Employee.employee_count += 1

    # ── Instance Method ───────────────────────────────────────────
    def display(self):
        print(f"Name       : {self.name}")
        print(f"Department : {self.department}")
        print(f"Salary     : {self.salary}")
        print(f"Company    : {Employee.company_name}")
        print(f"Active     : {self.is_active}")

    def give_raise(self, percent):
        self.salary += self.salary * (percent / 100)
        print(f"{self.name} got a {percent}% raise! New salary: {self.salary:.2f}")

# ── Creating Objects ──────────────────────────────────────────────
emp1 = Employee("Alice", "Engineering", 85000)
emp2 = Employee("Bob",   "Marketing",   72000)
emp3 = Employee("Charlie","Data",       91000)

# ── Accessing Attributes ──────────────────────────────────────────
print(emp1.name)                    # Alice
print(emp2.salary)                  # 72000
print(Employee.company_name)        # TechCorp
print(Employee.employee_count)      # 3

# ── Calling Methods ───────────────────────────────────────────────
emp1.display()
emp2.give_raise(10)

# COMMAND ----------

class Test:
    def __init__(self, name):
        self.name = name
        print("I am default constructor")
    
    def give_name(self):
        print(f"I am {self.name} method")

t = Test("Alice")
t.give_name()

t1 = Test("Bob")
t1.give_name()
# print(t)

# COMMAND ----------

# ── __init__ Constructor Deep Dive ────────────────────────────────

class BankAccount:

    bank_name = "National Bank"   # class variable

    def __init__(self, account_holder, account_number, initial_balance=0):
        # Required attributes
        self.account_holder  = account_holder
        self.account_number  = account_number

        # Optional with default value
        self.balance         = initial_balance

        # Derived attribute (computed inside __init__)
        self.account_type    = "Savings" if initial_balance >= 10000 else "Basic"

        # Private-style attribute (by convention)
        self._transaction_count = 0

        print(f"Account created for {self.account_holder} | Type: {self.account_type}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self._transaction_count += 1
        print(f"Deposited: {amount:,.2f} | Balance: {self.balance:,.2f}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        self._transaction_count += 1
        print(f"Withdrawn: {amount:,.2f} | Balance: {self.balance:,.2f}")

    def get_statement(self):
        print(f"\n{'='*40}")
        print(f"  Bank         : {BankAccount.bank_name}")
        print(f"  Account No   : {self.account_number}")
        print(f"  Holder       : {self.account_holder}")
        print(f"  Balance      : {self.balance:,.2f}")
        print(f"  Account Type : {self.account_type}")
        print(f"  Transactions : {self._transaction_count}")
        print(f"{'='*40}\n")

# Creating accounts
acc1 = BankAccount("Alice", "ACC-001", 15000)
acc2 = BankAccount("Bob",   "ACC-002")          # uses default 0

acc1.deposit(5000) #15000 + 5000 = 20000
acc1.withdraw(3000) #20000 - 3000 = 17000
acc1.get_statement()

acc2.deposit(1000)
acc2.get_statement()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Class Variables vs Instance Variables
# MAGIC
# MAGIC ```
# MAGIC Class Variable                    Instance Variable
# MAGIC ──────────────────────────────    ──────────────────────────────
# MAGIC Defined OUTSIDE __init__          Defined INSIDE __init__
# MAGIC Shared by ALL objects             Unique to EACH object
# MAGIC Accessed via ClassName.var        Accessed via self.var
# MAGIC Changed for everyone at once      Changing one doesn't affect others
# MAGIC ```

# COMMAND ----------

# ── Class vs Instance Variables ───────────────────────────────────

class Product:

    # Class Variables — same for all products
    company   = "ShopEasy"
    gst_rate  = 0.18            # 18% GST for all products
    item_count = 0

    def __init__(self, name, category, base_price):
        # Instance Variables — unique to each product
        self.name        = name
        self.category    = category
        self.base_price  = base_price
        self.in_stock    = True

        Product.item_count += 1

    def final_price(self):
        # Uses BOTH class variable (gst_rate) and instance variable (base_price)
        return self.base_price * (1 + Product.gst_rate)

    def display(self):
        print(f"{self.name:<15} | {self.category:<12} | "
              f"Base: {self.base_price:>8,.2f} | "
              f"Final: {self.final_price():>9,.2f}")

# Create products
p1 = Product("Laptop",     "Electronics", 55000)
p2 = Product("Python Book","Education",    1200)
p3 = Product("Headphones", "Electronics",  3500)

# Instance variables differ per object
print(f"{'Product':<15} | {'Category':<12} | {'Base':>12} | {'Final (GST)':>13}")
print("-" * 60)
p1.display()
p2.display()
p3.display()

# Class variable is shared — changing it affects ALL objects
print(f"\nTotal products catalogued: {Product.item_count}")

print("\nChanging GST rate to 12%...")
Product.gst_rate = 0.12         # affects ALL products instantly
p1.display()
p2.display()
p3.display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Types of Methods
# MAGIC
# MAGIC | Method Type      | Decorator        | First Parameter | Access To              |
# MAGIC |------------------|------------------|-----------------|------------------------|
# MAGIC | Instance Method  | None             | `self`          | Instance + Class data  |
# MAGIC | Class Method     | `@classmethod`   | `cls`           | Class data only        |
# MAGIC | Static Method    | `@staticmethod`  | None            | Neither (utility only) |

# COMMAND ----------

# ── Types of Methods ──────────────────────────────────────────────

class Temperature:

    unit = "Celsius"         # class variable

    def __init__(self, value):
        self.value = value   # instance variable

    # ── 1. Instance Method — accesses self (instance data) ────────
    def display(self):
        print(f"Temperature : {self.value}° {Temperature.unit}")

    def to_fahrenheit(self):
        return (self.value * 9/5) + 32

    def to_kelvin(self):
        return self.value + 273.15

    # ── 2. Class Method — accesses cls (class data) ───────────────
    @classmethod
    def set_unit(cls, unit):
        cls.unit = unit
        print(f"Unit changed to: {unit}")

    @classmethod
    def from_fahrenheit(cls, f_value):
        # Alternative constructor — creates object from Fahrenheit
        celsius = (f_value - 32) * 5/9
        return cls(round(celsius, 2))

    @classmethod
    def from_kelvin(cls, k_value):
        # Alternative constructor — creates object from Kelvin
        return cls(round(k_value - 273.15, 2))

    # ── 3. Static Method — utility function, no self or cls ───────
    @staticmethod
    def is_valid(value):
        return value >= -273.15    # absolute zero check

    @staticmethod
    def describe(value):
        if value < 0:    return "Freezing"
        elif value < 15: return "Cold"
        elif value < 25: return "Comfortable"
        elif value < 35: return "Warm"
        else:            return "Hot"

# ── Using Instance Methods ────────────────────────────────────────
t1 = Temperature(25)
t1.display()
print(f"In Fahrenheit : {t1.to_fahrenheit()}")
print(f"In Kelvin     : {t1.to_kelvin()}")

# ── Using Class Methods ───────────────────────────────────────────
t2 = Temperature.from_fahrenheit(98.6)   # body temperature
t3 = Temperature.from_kelvin(373.15)     # boiling point of water
print(f"\nBody temp     : {t2.value}° C")
print(f"Boiling point : {t3.value}° C")

# ── Using Static Methods ──────────────────────────────────────────
print(f"\nIs -300 valid : {Temperature.is_valid(-300)}")
print(f"Is -200 valid : {Temperature.is_valid(-200)}")
print(f"25°C feels    : {Temperature.describe(25)}")
print(f"38°C feels    : {Temperature.describe(38)}")

# COMMAND ----------

## 4. Types of Methods

| Method Type      | Decorator        | First Parameter | Access To              |
|------------------|------------------|-----------------|------------------------|
| Instance Method  | None             | `self`          | Instance + Class data  |
| Class Method     | `@classmethod`   | `cls`           | Class data only        |
| Static Method    | `@staticmethod`  | None            | Neither (utility only) |

# COMMAND ----------

# DBTITLE 1,Classes and Objects Examples
class DataPipeline:
    """Represents an ETL data pipeline."""
    
    pipeline_count = 0  # class variable (shared)
    
    def __init__(self, name: str, source: str, sink: str):
        """Constructor — called when object is created."""
        self.name   = name    # instance variables
        self.source = source
        self.sink   = sink
        self.status = "idle"
        DataPipeline.pipeline_count += 1
    
    def run(self):
        self.status = "running"
        print(f"▶ Pipeline '{self.name}': {self.source} → {self.sink}")
    
    def stop(self):
        self.status = "stopped"
        print(f"⏹ Pipeline '{self.name}' stopped.")
    
    def __str__(self):   # called by print()
        return f"Pipeline({self.name}, status={self.status})"
    
    def __repr__(self):  # unambiguous representation
        return f"DataPipeline(name={self.name!r}, source={self.source!r}, sink={self.sink!r})"


p1 = DataPipeline("sales_etl",    "SQL Server", "ADLS Gen2")
p2 = DataPipeline("customer_sync", "MongoDB",   "CosmosDB")

p1.run()
p2.run()
p1.stop()

print(p1)
print(repr(p2))
print("Total pipelines created:", DataPipeline.pipeline_count)

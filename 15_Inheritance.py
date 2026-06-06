# Databricks notebook source
# DBTITLE 1,Section 15: Inheritance in OOP
# MAGIC %md
# MAGIC ## 📌 15. Inheritance in OOP
# MAGIC - OOP -> Object Oriented Programming

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Inheritance
# MAGIC
# MAGIC **Inheritance** is a mechanism where a **child class** acquires the
# MAGIC attributes and methods of a **parent class** automatically.
# MAGIC
# MAGIC ```python
# MAGIC class Parent:           # Base / Super class
# MAGIC     pass
# MAGIC
# MAGIC class Child(Parent):    # Derived / Sub class
# MAGIC     pass
# MAGIC ```
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### Real World Analogy
# MAGIC
# MAGIC Parent       →  Child inherits
# MAGIC ─────────────────────────────────────────────
# MAGIC Human        →  Employee    (is a Human)
# MAGIC
# MAGIC Animal       →  Dog         (is an Animal)
# MAGIC
# MAGIC Vehicle      →  Car         (is a Vehicle)
# MAGIC
# MAGIC BankAccount  →  SavingsAccount (is a BankAccount)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why use Inheritance?
# MAGIC - **Reusability**  → write common code once in parent, reuse in all children
# MAGIC - **Extensibility** → add new features in child without modifying parent
# MAGIC - **Cleaner Code**  → avoids repeating the same attributes and methods
# MAGIC - **Real-world modeling** → mirrors how things are naturally related
# MAGIC
# MAGIC ### Types of Inheritance in Python
# MAGIC - Single       →  One parent, one child
# MAGIC - Multiple     →  Two or more parents, one child
# MAGIC - Multilevel   →  Grandparent → Parent → Child
# MAGIC - Hierarchical →  One parent, many children
# MAGIC - Hybrid       →  Combination of the above types
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Types of Inheritance — Overview
# MAGIC
# MAGIC ```
# MAGIC Single         Multiple          Multilevel        Hierarchical
# MAGIC ──────         ────────          ──────────        ────────────
# MAGIC   A               A   B             A                    A
# MAGIC   │               │ ╲ │             │                 ╱  │  ╲
# MAGIC   B               └──C             B               B    C    D
# MAGIC                                    │
# MAGIC                                    C
# MAGIC ```

# COMMAND ----------

# MAGIC %md
# MAGIC # Single level inheritance

# COMMAND ----------

class Dad: # Parent
    def house(self):
        print("I am from Dad class")

d = Dad()
d.house()

class Son(Dad): #Child
    def factory(self):
        print("I am from Son class")

s = Son()
s.factory()
s.house()

# COMMAND ----------

class Dad: # Parent
    def house(self):
        print("Red")
d = Dad()
d.house()

class Son(Dad): #Child
    def factory(self):
        print("White")
    def house(self):
        print("Blue")

s = Son()
s.factory()
s.house()

# COMMAND ----------

# MAGIC %md
# MAGIC # Multilevel Inheritance

# COMMAND ----------

class GrandFather:
    def house(self):
        print("I am from GrandFather class")
class Father(GrandFather):
    def factory(self):
        print("I am from Father class")
class Son(Father):
    def car(self):
        print("I am from Son class")
s = Son()
s.car()
s.factory()
s.house()

# COMMAND ----------

# MAGIC %md
# MAGIC # Hierarchical inheritance

# COMMAND ----------

class Father:
    def house(self):
        print("Father house")

class Son1(Father):
    def factory(self):
        print("Son1 factory")

class Son2(Father):
    def market(self):
        print("Son2 market")

s1 = Son1()
s1.factory()
s1.house()

s2 = Son2()
s2.house()
s2.market()


# COMMAND ----------

# MAGIC %md
# MAGIC # Multiple Inheritance

# COMMAND ----------

class Father:
    def house(self):
        print("Father house")

class Mom:
    def shop(self):
        print("Mom shop")

class Daughther(Father, Mom):
    def market(self):
        print("Son2 market")

class Son(Father, Mom):
    def car(self):
        print("Son car")

d = Daughther()
d.house()
d.market()
d.shop()

s = Son()
s.car()
s.house()
s.shop()



# COMMAND ----------

# ── Types of Inheritance Quick Demo ──────────────────────────────

# ── 1. Single Inheritance ─────────────────────────────────────────
class Animal:
    def breathe(self):
        print("Breathing...")

class Dog(Animal):                   # Dog ← Animal
    def bark(self):
        print("Woof!")

# ── 2. Multiple Inheritance ───────────────────────────────────────
class Flyable:
    def fly(self):
        print("Flying...")

class Swimmable:
    def swim(self):
        print("Swimming...")

class Duck(Flyable, Swimmable):      # Duck ← Flyable + Swimmable
    def quack(self):
        print("Quack!")

# ── 3. Multilevel Inheritance ────────────────────────────────────
class LivingBeing:
    def exist(self):
        print("I exist.")

class Mammal(LivingBeing):           # Mammal ← LivingBeing
    def breathe(self):
        print("Breathing with lungs.")

class Human(Mammal):                 # Human ← Mammal ← LivingBeing
    def speak(self):
        print("Speaking...")

# ── 4. Hierarchical Inheritance ──────────────────────────────────
class Vehicle:
    def move(self):
        print("Moving...")

class Car(Vehicle):                  # Car   ← Vehicle
    def honk(self):
        print("Beep beep!")

class Truck(Vehicle):                # Truck ← Vehicle
    def load(self):
        print("Loading cargo...")

class Bike(Vehicle):                 # Bike  ← Vehicle
    def wheelie(self):
        print("Doing a wheelie!")

# ── Testing all types ─────────────────────────────────────────────
print("── Single ───────────────────────────────")
d = Dog()
d.breathe()                          # from Animal
d.bark()                             # from Dog

print("\n── Multiple ─────────────────────────────")
duck = Duck()
duck.fly()                           # from Flyable
duck.swim()                          # from Swimmable
duck.quack()                         # from Duck

print("\n── Multilevel ───────────────────────────")
h = Human()
h.exist()                            # from LivingBeing
h.breathe()                          # from Mammal
h.speak()                            # from Human

print("\n── Hierarchical ─────────────────────────")
for v in [Car(), Truck(), Bike()]:
    v.move()                         # all inherit from Vehicle

print("\n── Inheritance Check ─────────────────────")
print(f"Duck is Flyable   : {isinstance(duck, Flyable)}")
print(f"Duck is Swimmable : {isinstance(duck, Swimmable)}")
print(f"Human is Mammal   : {isinstance(h, Mammal)}")
print(f"Human is LivingBeing: {isinstance(h, LivingBeing)}")

# Databricks notebook source
# DBTITLE 1,Operators in Python
# MAGIC %md
# MAGIC ## 📌 5. Operators in Python

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Operators
# MAGIC
# MAGIC Operators are special symbols or keywords used to perform operations on values and variables.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 1. Arithmetic Operators
# MAGIC
# MAGIC Used to perform basic mathematical operations.
# MAGIC
# MAGIC | Operator | Name           | Example   | Result |
# MAGIC |----------|----------------|-----------|--------|
# MAGIC | `+`      | Addition       | `5 + 3`   | `8`    |
# MAGIC | `-`      | Subtraction    | `5 - 3`   | `2`    |
# MAGIC | `*`      | Multiplication | `5 * 3`   | `15`   |
# MAGIC | `/`      | Division       | `5 / 2`   | `2.5`  |
# MAGIC | `//`     | Floor Division | `5 // 2`  | `2`    |
# MAGIC | `%`      | Modulus        | `5 % 2`   | `1`    |
# MAGIC | `**`     | Exponentiation | `5 ** 2`  | `25`   |
# MAGIC
# MAGIC ```python
# MAGIC a, b = 10, 3
# MAGIC print(a + b)   # 13
# MAGIC print(a // b)  # 3  (integer division)
# MAGIC print(a % b)   # 1  (remainder)
# MAGIC print(a ** b)  # 1000
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 2. Comparison (Relational) Operators
# MAGIC
# MAGIC Used to compare two values. Always return a Boolean (`True` or `False`).
# MAGIC
# MAGIC | Operator | Meaning                  | Example   | Result  |
# MAGIC |----------|--------------------------|-----------|---------|
# MAGIC | `==`     | Equal to                 | `5 == 5`  | `True`  |
# MAGIC | `!=`     | Not equal to             | `5 != 3`  | `True`  |
# MAGIC | `>`      | Greater than             | `5 > 3`   | `True`  |
# MAGIC | `<`      | Less than                | `5 < 3`   | `False` |
# MAGIC | `>=`     | Greater than or equal to | `5 >= 5`  | `True`  |
# MAGIC | `<=`     | Less than or equal to    | `3 <= 5`  | `True`  |
# MAGIC
# MAGIC ```python
# MAGIC x = 10
# MAGIC print(x > 5)    # True
# MAGIC print(x == 10)  # True
# MAGIC print(x != 10)  # False
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 3. Logical Operators
# MAGIC
# MAGIC Used to combine multiple conditions.
# MAGIC
# MAGIC | Operator | Description                            | Example              | Result  |
# MAGIC |----------|----------------------------------------|----------------------|---------|
# MAGIC | `and`    | True if **both** conditions are True   | `True and False`     | `False` |
# MAGIC | `or`     | True if **at least one** is True       | `True or False`      | `True`  |
# MAGIC | `not`    | Reverses the boolean value             | `not True`           | `False` |
# MAGIC
# MAGIC ```python
# MAGIC a, b = 10, 5
# MAGIC print(a > 5 and b < 10)  # True
# MAGIC print(a < 5 or b < 10)   # True
# MAGIC print(not (a == 10))      # False
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 4. Assignment Operators
# MAGIC
# MAGIC Used to assign and update variable values.
# MAGIC
# MAGIC | Operator | Equivalent To  | Example   |
# MAGIC |----------|----------------|-----------|
# MAGIC | `=`      | Assign         | `x = 5`   |
# MAGIC | `+=`     | `x = x + n`   | `x += 3`  |
# MAGIC | `-=`     | `x = x - n`   | `x -= 3`  |
# MAGIC | `*=`     | `x = x * n`   | `x *= 2`  |
# MAGIC | `/=`     | `x = x / n`   | `x /= 2`  |
# MAGIC | `//=`    | `x = x // n`  | `x //= 2` |
# MAGIC | `%=`     | `x = x % n`   | `x %= 3`  |
# MAGIC | `**=`    | `x = x ** n`  | `x **= 2` |
# MAGIC
# MAGIC ```python
# MAGIC x = 10
# MAGIC x += 5   # x is now 15
# MAGIC x *= 2   # x is now 30
# MAGIC x //= 4  # x is now 7
# MAGIC print(x) # 7
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 5. Bitwise Operators
# MAGIC
# MAGIC Operate on integers at the binary (bit) level.
# MAGIC
# MAGIC | Operator | Name         | Example   | Result |
# MAGIC |----------|--------------|-----------|--------|
# MAGIC | `&`      | AND          | `5 & 3`   | `1`    |
# MAGIC | `\|`     | OR           | `5 \| 3`  | `7`    |
# MAGIC | `^`      | XOR          | `5 ^ 3`   | `6`    |
# MAGIC | `~`      | NOT          | `~5`      | `-6`   |
# MAGIC | `<<`     | Left shift   | `5 << 1`  | `10`   |
# MAGIC | `>>`     | Right shift  | `5 >> 1`  | `2`    |
# MAGIC
# MAGIC Rule: bit is 1 only if BOTH bits are 1.
# MAGIC
# MAGIC
# MAGIC ```python
# MAGIC print(5 & 3)   # 1   → 0101 & 0011 = 0001
# MAGIC print(5 | 3)   # 7   → 0101 | 0011 = 0111
# MAGIC print(5 << 1)  # 10  → shift bits left by 1
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 6. Identity Operators
# MAGIC
# MAGIC Check whether two variables point to the **same object in memory**.
# MAGIC
# MAGIC | Operator | Description                        | Example       |
# MAGIC |----------|------------------------------------|---------------|
# MAGIC | `is`     | True if same object                | `a is b`      |
# MAGIC | `is not` | True if NOT the same object        | `a is not b`  |
# MAGIC
# MAGIC ```python
# MAGIC a = [1, 2, 3]
# MAGIC b = a         # same reference
# MAGIC c = [1, 2, 3] # different object, same values
# MAGIC
# MAGIC print(a is b)      # True
# MAGIC print(a is c)      # False
# MAGIC print(a == c)      # True  (values are equal, but not same object)
# MAGIC ```
# MAGIC
# MAGIC > **Note:** Use `==` to compare values, `is` to compare object identity.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 7. Membership Operators
# MAGIC
# MAGIC Check whether a value exists within a sequence (list, string, tuple, etc.).
# MAGIC
# MAGIC | Operator | Description                       | Example          |
# MAGIC |----------|-----------------------------------|------------------|
# MAGIC | `in`     | True if value is in the sequence  | `3 in [1,2,3]`   |
# MAGIC | `not in` | True if value is NOT in sequence  | `5 not in [1,2]` |
# MAGIC
# MAGIC ```python
# MAGIC fruits = ["apple", "banana", "cherry"]
# MAGIC print("apple" in fruits)      # True
# MAGIC print("mango" not in fruits)  # True
# MAGIC
# MAGIC name = "Databricks"
# MAGIC print("Data" in name)         # True
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 8. Operator Precedence (Highest to Lowest)
# MAGIC
# MAGIC When multiple operators appear in an expression, Python follows this order:
# MAGIC
# MAGIC | Priority | Operator(s)              |
# MAGIC |----------|--------------------------|
# MAGIC | 1 (High) | `**`                     |
# MAGIC | 2        | `~`, `+`, `-` (unary)    |
# MAGIC | 3        | `*`, `/`, `//`, `%`      |
# MAGIC | 4        | `+`, `-`                 |
# MAGIC | 5        | `<<`, `>>`               |
# MAGIC | 6        | `&`                      |
# MAGIC | 7        | `^`                      |
# MAGIC | 8        | `\|`                     |
# MAGIC | 9        | `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`, `in` |
# MAGIC | 10       | `not`                    |
# MAGIC | 11       | `and`                    |
# MAGIC | 12 (Low) | `or`                     |
# MAGIC
# MAGIC ```python
# MAGIC # Without parentheses
# MAGIC result = 2 + 3 * 4     # 14  (multiplication first)
# MAGIC
# MAGIC # With parentheses (override precedence)
# MAGIC result = (2 + 3) * 4   # 20
# MAGIC ```
# MAGIC
# MAGIC > **Best Practice:** Use parentheses to make complex expressions explicit and readable.

# COMMAND ----------

# DBTITLE 1,Operator Examples
# Arithmetic
print("Arithmetic:", 10+3, 10-3, 10*3, 10/3, 10//3, 10%3, 10**3)

# Comparison
a, b = 10, 20
print("Comparison:", a==b, a!=b, a<b, a>b, a<=b, a>=b)

# Logical
print("Logical:", True and False, True or False, not True)

# Bitwise
print("Bitwise:", 5&3, 5|3, 5^3, ~5, 5<<1, 5>>1)

# Assignment shortcuts
x = 10
for op, lbl in [(lambda: x.__iadd__(5),'+='),(lambda: None, '')]:
    pass
x += 5;  print("x += 5 ->", x)
x -= 3;  print("x -= 3 ->", x)
x *= 2;  print("x *= 2 ->", x)
x //= 3; print("x //=3 ->", x)

# Identity & Membership
my_list = [1, 2, 3]
print("2 in list:",  2 in my_list)
print("5 not in:",   5 not in my_list)
print("a is None:",  a is None)
print("a is not None:", a is not None)

# COMMAND ----------

# DBTITLE 1,examples
amount = 1200
tax = amount * 0.18
total = amount + tax
print(total)

if total > 1000:
    discount = total * 0.10
    total -= discount

print(total)

# COMMAND ----------

# ── Arithmetic Operators ──────────────────────────────────────────
a, b = 17, 5

print("Addition       :", a + b)    # 22
print("Subtraction    :", a - b)    # 12
print("Multiplication :", a * b)    # 85
print("Division       :", a / b)    # 3.4
print("Floor Division :", a // b)   # 3  → drops decimal
print("Modulus        :", a % b)    # 2  → remainder
print("Exponentiation :", a ** b)   # 1419857

# Real-world: split a bill
total_bill = 1350
people     = 4
each_pays  = total_bill // people
leftover   = total_bill %  people
print(f"\nEach person pays ₹{each_pays}, leftover ₹{leftover}")

# COMMAND ----------

# ── Comparison Operators ──────────────────────────────────────────
score = 72

print("score == 100 :", score == 100)  # False
print("score != 100 :", score != 100)  # True
print("score >  60  :", score >  60)   # True
print("score <  60  :", score <  60)   # False
print("score >= 72  :", score >= 72)   # True
print("score <= 50  :", score <= 50)   # False

# Real-world: grade classifier
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "F"
print(f"\nGrade for score {score}: {grade}")

# COMMAND ----------

# ── Logical Operators ─────────────────────────────────────────────
age        = 25
has_id     = True
is_member  = False

# and → both must be True
print("Can enter VIP  :", age >= 18 and has_id)       # True

# or  → at least one must be True
print("Gets discount  :", age < 18 or is_member)      # False

# not → flips the boolean
print("Not a member   :", not is_member)               # True

# Real-world: loan eligibility
salary      = 60000
credit_score = 720
has_defaults = False

eligible = salary >= 50000 and credit_score >= 700 and not has_defaults
print(f"\nLoan eligible: {eligible}")                  # True

# COMMAND ----------

# ── Assignment Operators ──────────────────────────────────────────
balance = 1000
print("Start          :", balance)   # 1000

balance += 500   # deposit
print("After deposit  :", balance)   # 1500

balance -= 200   # withdrawal
print("After withdraw :", balance)   # 1300

balance *= 1.05  # 5% interest
print("After interest :", balance)   # 1365.0

balance //= 1    # strip decimals
print("Rounded        :", balance)   # 1365.0

# Augmented on strings and lists too
tag = "Data"
tag += "bricks"
print("\nString +=      :", tag)      # Databricks

items = [1, 2]
items += [3, 4]
print("List +=        :", items)     # [1, 2, 3, 4]

# COMMAND ----------

# ── Bitwise Operators ─────────────────────────────────────────────
x, y = 12, 10   # 12 = 1100,  10 = 1010  (binary)

print("AND  (x & y) :", x & y)    # 8   → 1000
print("OR   (x | y) :", x | y)    # 14  → 1110
print("XOR  (x ^ y) :", x ^ y)    # 6   → 0110
print("NOT  (~x)    :", ~x)        # -13 → flips all bits
print("Left  shift  :", x << 1)   # 24  → multiply by 2
print("Right shift  :", x >> 1)   # 6   → divide by 2

# Real-world: check if a number is even or odd using &
for n in [4, 7, 12, 19]:
    parity = "Even" if (n & 1) == 0 else "Odd"
    print(f"  {n} → {parity}")

# COMMAND ----------

# ── Identity Operators ────────────────────────────────────────────
a = [1, 2, 3]
b = a             # same object in memory
c = [1, 2, 3]     # new object, same values

print("a is b     :", a is b)       # True  → same reference
print("a is c     :", a is c)       # False → different objects
print("a == c     :", a == c)       # True  → same values

# None checks — best practice uses 'is', not '=='
result = None
print("\nresult is None     :", result is None)      # True
print("result is not None :", result is not None)   # False

# Real-world: function returning None on failure
def find_user(uid, db):
    return db.get(uid)

db = {101: "Alice", 102: "Bob"}
user = find_user(999, db)

if user is None:
    print("\nUser not found")
else:
    print(f"\nFound: {user}")

# COMMAND ----------

# ── Membership Operators ──────────────────────────────────────────
fruits = ["apple", "mango", "cherry", "banana"]

print("'mango'  in fruits :", "mango"  in fruits)      # True
print("'grape'  in fruits :", "grape"  in fruits)      # False
print("'kiwi' not in fruits:", "kiwi" not in fruits)   # True

# Works on strings
sentence = "Databricks supports Apache Spark"
print("\n'Spark'  in sentence :", "Spark"  in sentence)   # True
print("'Hadoop' in sentence :", "Hadoop" in sentence)   # False

# Works on dictionaries (checks keys)
config = {"host": "localhost", "port": 8080, "debug": True}
print("\n'port'    in config :", "port"    in config)    # True
print("'timeout' in config :", "timeout" in config)    # False

# Real-world: access control
allowed_roles = {"admin", "editor", "viewer"}
user_role = "editor"
if user_role in allowed_roles:
    print(f"\nAccess granted for role: {user_role}")
else:
    print(f"\nAccess denied for role: {user_role}")

# COMMAND ----------

# ── Operator Precedence ───────────────────────────────────────────

# Without parentheses — precedence decides the order
expr1 = 2 + 3 * 4 ** 2      # 4**2=16 → 3*16=48 → 2+48 = 50
expr2 = 10 - 4 / 2 + 1      # 4/2=2.0 → 10-2.0+1 = 9.0
expr3 = True or False and False  # 'and' binds tighter → False and False=False → True or False = True

print("2 + 3 * 4 ** 2      :", expr1)  # 50
print("10 - 4 / 2 + 1      :", expr2)  # 9.0
print("True or False and False:", expr3)  # True

# With parentheses — you control the order
expr4 = (2 + 3) * (4 ** 2)  # 5 * 16 = 80
expr5 = (10 - 4) / (2 + 1)  # 6 / 3  = 2.0

print("\n(2+3) * (4**2)      :", expr4)  # 80
print("(10-4) / (2+1)      :", expr5)   # 2.0

# Tip: always use parentheses in mixed logical + comparison expressions
x = 15
result = x > 10 and x % 2 == 1   # True (15 is > 10 and odd)
print(f"\n{x} > 10 and odd?   :", result)

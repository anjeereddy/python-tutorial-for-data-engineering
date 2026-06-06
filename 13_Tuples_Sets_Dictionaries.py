# Databricks notebook source
# DBTITLE 1,Section 13: Tuples Sets Dictionaries
# MAGIC %md
# MAGIC ## 📌 13. Tuples, Sets & Dictionaries

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Tuples
# MAGIC
# MAGIC A **Tuple** is an ordered, immutable collection of items.
# MAGIC Tuples are similar to lists but with one key difference —
# MAGIC **once created, they cannot be modified.**
# MAGIC
# MAGIC Tuples are defined using **parentheses `()`**
# MAGIC
# MAGIC ### 1. When to use Tuples over Lists?
# MAGIC - Data that should **not change** (coordinates, RGB colors, DB records)
# MAGIC - **Faster** than lists for read-only operations
# MAGIC - Can be used as **dictionary keys** (lists cannot)
# MAGIC - Used to **return multiple values** from a function
# MAGIC
# MAGIC
# MAGIC
# MAGIC

# COMMAND ----------

t7 = tuple("Python")
print("From string   :", t7)           # ('P', 'y', 't', 'h', 'o', 'n')
print(type(t7))

# COMMAND ----------

# ── Creating Tuples ───────────────────────────────────────────────

# Empty tuple
t0 = ()
print("Empty         :", t0)           # ()

# Single item tuple — MUST have trailing comma
t1 = (42,)
print("Single item   :", t1)           # (42,)
print("Without comma :", (42))         # 42  ← this is just int, NOT a tuple

# Multiple items
t2 = (1, 2, 3, 4, 5)
print("Multiple      :", t2)           # (1, 2, 3, 4, 5)

# Mixed data types
t3 = (1, "Python", 3.14, True)
print("Mixed types   :", t3)           # (1, 'Python', 3.14, True)

# Nested tuple
t4 = ((1, 2), (3, 4), (5, 6))
print("Nested        :", t4)           # ((1, 2), (3, 4), (5, 6))

# Without parentheses — packing
t5 = 10, 20, 30
print("Packed        :", t5)           # (10, 20, 30)
print("Type          :", type(t5))     # <class 'tuple'>

# From a list
t6 = tuple([1, 2, 3])
print("From list     :", t6)           # (1, 2, 3)

# From a string
t7 = tuple("Python")
print("From string   :", t7)           # ('P', 'y', 't', 'h', 'o', 'n')

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 2. Tuple Indexing
# MAGIC
# MAGIC Each item in a tuple has a **position (index)**, starting from `0`.
# MAGIC
# MAGIC ```
# MAGIC Tuple  :  10   20   30   40   50
# MAGIC Index  :   0    1    2    3    4   ← Positive
# MAGIC Index  :  -5   -4   -3   -2   -1  ← Negative
# MAGIC ```
# MAGIC

# COMMAND ----------

# ── Tuple Indexing ────────────────────────────────────────────────
t = (10, 20, 30, 40, 50)

# Positive indexing
print("First item    :", t[0])     # 10
print("Second item   :", t[1])     # 20
print("Last item     :", t[4])     # 50

# Negative indexing (from the end)
print("Last item     :", t[-1])    # 50
print("Second last   :", t[-2])    # 40
print("First item    :", t[-5])    # 10

# Nested tuple indexing
t2 = ((1, 2), (3, 4), (5, 6))
print("Nested [0]    :", t2[0])        # (1, 2)
print("Nested [0][1] :", t2[0][1])     # 2
print("Nested [2][0] :", t2[2][0])     # 5

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Tuple Slicing
# MAGIC
# MAGIC Extract a portion using `[start : stop : step]`
# MAGIC
# MAGIC - **start** → index to begin (inclusive)
# MAGIC - **stop**  → index to end (exclusive)
# MAGIC - **step**  → jump interval

# COMMAND ----------

# ── Tuple Slicing ─────────────────────────────────────────────────
t = (10, 20, 30, 40, 50, 60, 70)

print("t[0:3]   :", t[0:3])      # (10, 20, 30)    → index 0,1,2
print("t[2:5]   :", t[2:5])      # (30, 40, 50)    → index 2,3,4
print("t[:4]    :", t[:4])       # (10, 20, 30, 40) → start to index 3
print("t[4:]    :", t[4:])       # (50, 60, 70)    → index 4 to end
print("t[:]     :", t[:])        # (10, 20, 30, 40, 50, 60, 70) → all
print("t[::2]   :", t[::2])      # (10, 30, 50, 70) → every 2nd item
print("t[::-1]  :", t[::-1])     # (70, 60, 50, 40, 30, 20, 10) → reversed
print("t[1:6:2] :", t[1:6:2])   # (20, 40, 60)    → index 1,3,5

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Tuple Operations
# MAGIC

# COMMAND ----------

# ── Tuple Operations ──────────────────────────────────────────────
t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenation
print("Concat     :", t1 + t2)         # (1, 2, 3, 4, 5, 6)

# Repetition
print("Repeat     :", t1 * 3)          # (1, 2, 3, 1, 2, 3, 1, 2, 3)

# Length
print("Length     :", len(t1))         # 3

# Membership
print("2 in t1    :", 2 in t1)         # True
print("9 in t1    :", 9 in t1)         # False
print("9 not in t1:", 9 not in t1)     # True

# Min, Max, Sum
nums = (4, 1, 7, 2, 9, 3)
print("Min        :", min(nums))        # 1
print("Max        :", max(nums))        # 9
print("Sum        :", sum(nums))        # 26

# Sorting (returns a list, not a tuple)
print("Sorted     :", sorted(nums))     # [1, 2, 3, 4, 7, 9]
print("Descending :", sorted(nums, reverse=True))  # [9, 7, 4, 3, 2, 1]

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Tuple Methods
# MAGIC
# MAGIC Tuples have only **2 built-in methods** (because they are immutable).
# MAGIC
# MAGIC | Method      | Description                              |
# MAGIC |-------------|------------------------------------------|
# MAGIC | `count(x)`  | Returns how many times `x` appears       |
# MAGIC | `index(x)`  | Returns the index of first occurrence of `x` |

# COMMAND ----------

# ── Tuple Methods ─────────────────────────────────────────────────
t = (1, 2, 3, 2, 4, 2, 5) #values
#.   0, 1, 2, 3, 4, 5, 6 #indexes

# value 5 -> 6

# count() — how many times a value appears
print("count(2)  :", t.count(2))       # 3
print("count(5)  :", t.count(5))       # 1
print("count(9)  :", t.count(9))       # 0 → not found, returns 0

# index() — position of first occurrence
print("index(2)  :", t.index(2))       # 1 → first 2 is at index 1
print("index(4)  :", t.index(4))       # 4
print("index(5)  :", t.index(5))       # 6

# index with start and stop range
print("index(2, 2)   :", t.index(2, 2))      # 3 → search from index 2
print("index(2, 2, 5):", t.index(4, 2, 5))   # 3 → search between index 2 and 5

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Tuple Immutability
# MAGIC
# MAGIC Tuples **cannot be changed** after creation.
# MAGIC You cannot add, remove, or modify items.

# COMMAND ----------

# ── Tuple Immutability ────────────────────────────────────────────
t = (1, 2, 3, 4, 5)

# ❌ Cannot modify
try:
    t[0] = 99
except TypeError as e:
    print("Modify error :", e)
# TypeError: 'tuple' object does not support item assignment

# ❌ Cannot delete an item
try:
    del t[0]
except TypeError as e:
    print("Delete error :", e)
# TypeError: 'tuple' object doesn't support item deletion

# ✅ You CAN delete the entire tuple
t2 = (10, 20, 30)
del t2
# print(t2)  # NameError: name 't2' is not defined

# ✅ Workaround — convert to list, modify, convert back
t3 = (1, 2, 3, 4, 5)
temp = list(t3)       # convert to list
temp[0] = 99          # modify
t3 = tuple(temp)      # convert back
print("Modified :", t3)   # (99, 2, 3, 4, 5)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. Tuple Unpacking
# MAGIC
# MAGIC Assign each value in a tuple directly to individual variables.

# COMMAND ----------

# ── Tuple Unpacking ───────────────────────────────────────────────

# Basic unpacking
t = (10, 20, 30)
a, b, c = t
print("a :", a)    # 10
print("b :", b)    # 20
print("c :", c)    # 30

# Swap variables using tuple unpacking
x, y = 5, 10
x, y = y, x
print("x :", x)    # 10
print("y :", y)    # 5

# Extended unpacking with * (star)
t2 = (1, 2, 3, 4, 5)
first, *middle, last = t2
print("First  :", first)     # 1
print("Middle :", middle)    # [2, 3, 4]
print("Last   :", last)      # 5

# Ignore values using _ (underscore)
t3 = ("Alice", 25, "Engineer", "Bangalore")
name, age, _, city = t3
print("Name :", name)        # Alice
print("Age  :", age)         # 25
print("City :", city)        # Bangalore

# Unpack nested tuple
t4 = ((1, 2), (3, 4))
(a, b), (c, d) = t4
print(a, b, c, d)            # 1 2 3 4

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. Tuples vs Lists
# MAGIC
# MAGIC | Feature         | Tuple `()`          | List `[]`            |
# MAGIC |-----------------|---------------------|----------------------|
# MAGIC | Mutable         | ❌ No               | ✅ Yes               |
# MAGIC | Syntax          | `(1, 2, 3)`         | `[1, 2, 3]`          |
# MAGIC | Speed           | ✅ Faster           | Slower               |
# MAGIC | Methods         | Only 2              | 11+ methods          |
# MAGIC | Dict Key        | ✅ Can be used      | ❌ Cannot be used    |
# MAGIC | Use case        | Fixed data          | Dynamic data         |

# COMMAND ----------

# ── Tuples vs Lists ───────────────────────────────────────────────
import time

# Speed comparison
size = 10_000_000

start = time.time()
t = tuple(range(size))
print("Tuple creation :", round(time.time() - start, 4), "sec")

start = time.time()
l = list(range(size))
print("List  creation :", round(time.time() - start, 4), "sec")

# Memory comparison
import sys
t = (1, 2, 3, 4, 5)
l = [1, 2, 3, 4, 5]
print("\nTuple memory :", sys.getsizeof(t), "bytes")
print("List  memory :", sys.getsizeof(l), "bytes")

# Tuple as dictionary key ✅
locations = {(12.97, 77.59): "Bangalore", (19.07, 72.87): "Mumbai"}
print("\nLocation :", locations[(12.97, 77.59)])   # Bangalore

# List as dictionary key ❌
try:
    d = {[1, 2]: "value"}
except TypeError as e:
    print("List as key  :", e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Quick Reference
# MAGIC
# MAGIC | Operation              | Syntax                  | Result                  |
# MAGIC |------------------------|-------------------------|-------------------------|
# MAGIC | Create                 | `t = (1, 2, 3)`         | `(1, 2, 3)`             |
# MAGIC | Single item            | `t = (1,)`              | `(1,)`                  |
# MAGIC | Index                  | `t[0]`                  | first item              |
# MAGIC | Negative index         | `t[-1]`                 | last item               |
# MAGIC | Slice                  | `t[1:3]`                | items at index 1, 2     |
# MAGIC | Reverse                | `t[::-1]`               | reversed tuple          |
# MAGIC | Length                 | `len(t)`                | number of items         |
# MAGIC | Concatenate            | `t1 + t2`               | joined tuple            |
# MAGIC | Repeat                 | `t * 3`                 | repeated tuple          |
# MAGIC | Count                  | `t.count(x)`            | occurrences of x        |
# MAGIC | Find index             | `t.index(x)`            | position of x           |
# MAGIC | Unpack                 | `a, b, c = t`           | assign to variables     |
# MAGIC | Convert to list        | `list(t)`               | mutable version         |
# MAGIC | Convert to tuple       | `tuple(l)`              | immutable version       |

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Sets
# MAGIC
# MAGIC A **Set** is an unordered, unindexed collection of **unique** items.
# MAGIC Sets are defined using **curly braces `{}`**
# MAGIC
# MAGIC ```python
# MAGIC my_set = {1, 2, 3}
# MAGIC ```
# MAGIC
# MAGIC ### Key Characteristics
# MAGIC - **Unordered**  → items have no fixed position
# MAGIC - **Unique**     → no duplicate values allowed
# MAGIC - **Mutable**    → items can be added or removed
# MAGIC - **Unindexed**  → cannot access items by index
# MAGIC
# MAGIC ### When to use Sets?
# MAGIC - Remove **duplicates** from a collection
# MAGIC - **Membership testing** (faster than lists)
# MAGIC - Perform **mathematical set operations** (union, intersection, etc.)

# COMMAND ----------

uber_cities1 = {"chennai","bangalore","mumbai","delhi","chennai","bangalore"}
uber_cities2 = {"chennai","bangalore","CSK"}

unique_cities = uber_cities1.union(uber_cities2)
common_cities = uber_cities1.intersection(uber_cities2)
diff_cities = uber_cities1.difference(uber_cities2)

print(unique_cities)
print(common_cities)
print(diff_cities)

my_set = {1,2,3}
print(my_set)
#add and remove
my_set.add(4)
my_set.remove(3)
print(my_set)

#If we need to replace an element, only remove and add is an option
# my_set.remove(8)
# #safe delete
# my_set.discard(8)

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Dictionaries
# MAGIC
# MAGIC A **Dictionary** is an ordered, mutable collection of
# MAGIC **key-value pairs**.
# MAGIC Dictionaries are defined using **curly braces `{}`**
# MAGIC
# MAGIC ### Key Characteristics
# MAGIC - **Ordered**     → maintains insertion order (Python 3.7+)
# MAGIC - **Mutable**     → items can be added, changed, or removed
# MAGIC - **Key-Value**   → every item is a pair of key and value
# MAGIC - **Unique Keys** → no duplicate keys allowed
# MAGIC - **Fast Lookup** → finding a value by key is very fast
# MAGIC
# MAGIC ### When to use Dictionaries?
# MAGIC - Store data with **labels** (name, age, salary)
# MAGIC - **Lookup tables** (country → capital, word → meaning)
# MAGIC - Represent **real world objects** (employee, product, config)
# MAGIC - Count **frequency** of items

# COMMAND ----------

d2 = {
    "name"    : "Bob",
    "age"     : 30,
    "salary"  : 75000.50,
    "active"  : True,
    "skills"  : ["Python", "SQL", "Spark"]
}
print("Mixed values  :", d2)

# COMMAND ----------

# ── Creating Dictionaries ─────────────────────────────────────────

# Empty dictionary
d0 = {}
print("Empty dict    :", d0)             # {}
print("Type          :", type(d0))       # <class 'dict'>

# Basic dictionary
d1 = {
    "name": "Alice", # key:value -> pair
    "age": 25, 
    "city": "Bangalore",
    "country":"India"
    }
print("Basic dict    :", d1)

# Mixed value types
d2 = {
    "name"    : "Bob",
    "age"     : 30,
    "salary"  : 75000.50,
    "active"  : True,
    "skills"  : ["Python", "SQL", "Spark"]
}
print("Mixed values  :", d2)

# Using dict() constructor
d3 = dict(name="Charlie", age=28, city="Mumbai")
print("dict()        :", d3)

# From list of tuples
d4 = dict([("name", "Diana"), ("age", 22), ("city", "Delhi")])
print("From tuples   :", d4)

# From two lists using zip()
keys   = ["name", "age", "city"]
values = ["Eve", 35, "Chennai"]
d5 = dict(zip(keys, values))
print("From zip      :", d5)

# Nested dictionary
d6 = {
    "employee1": {"name": "Alice", "age": 25},
    "employee2": {"name": "Bob",   "age": 30}
}
print("Nested dict   :", d6)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Accessing Dictionary Items
# MAGIC
# MAGIC Values are accessed using their **keys**, not by index position.
# MAGIC
# MAGIC ```
# MAGIC dict["key"]    → returns value, raises KeyError if key missing
# MAGIC dict.get("key") → returns value, returns None if key missing
# MAGIC ```

# COMMAND ----------

# ── Accessing Items ───────────────────────────────────────────────
emp = {
    "name"   : "Alice",
    "age"    : 25,
    "city"   : "Bangalore",
    "salary" : 85000
}

# Using square bracket []
print("Name          :", emp["name"])      # Alice
print("Age           :", emp["age"])       # 25

# ❌ KeyError if key doesn't exist
try:
    print(emp["department"])
except KeyError as e:
    print("KeyError      :", e)             # 'department'

# ✅ Using get() — safe access
print("get name      :", emp.get("name"))          # Alice
print("get dept      :", emp.get("department"))     # None
print("get default   :", emp.get("department", "IT")) # IT ← default value

# Accessing nested dictionary
company = {
    "name" : "TechCorp",
    "ceo"  : {"name": "Alice", "age": 45},
    "hq"   : {"city": "Bangalore", "country": "India"}
}
print("CEO name      :", company["ceo"]["name"])         # Alice
print("HQ city       :", company["hq"]["city"])          # Bangalore
print("CEO age       :", company.get("ceo").get("age"))  # 45

# COMMAND ----------

company = {
    "name" : "TechCorp",
    "ceo"  : {"name": "Alice", "age": 45},
    "hq"   : {"city": "Bangalore", "country": "India"}
}
# print("CEO name      :", company["ceo"]["name"])         # Alice
# print("HQ city       :", company["hq"]["city"])          # Bangalore
# print("CEO age       :", company.get("ceo").get("age"))  # 45
# print(company)
# company["city"] = "San Franciso"

# print(company)
# company["hq"] = {"city": "Chennai", "country": "India"}
print(company["hq"].keys())


# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Adding and Updating Items

# COMMAND ----------

# ── Adding Items ──────────────────────────────────────────────────
emp = {"name": "Alice", "age": 25}
print("Original      :", emp)

# Add new key-value pair
emp["city"]       = "Bangalore"
emp["department"] = "Engineering"
print("After add     :", emp)

# ── Updating Items ────────────────────────────────────────────────
# Update existing key
emp["age"]  = 26
emp["city"] = "Mumbai"
print("After update  :", emp)

# update() — add or update multiple keys at once
emp.update({"salary": 90000, "age": 27, "skills": ["Python", "SQL"]})
print("After update():", emp)

# update() using keyword arguments
emp.update(city="Delhi", department="Data Engineering")
print("update kwargs :", emp)

# setdefault() — adds key only if it doesn't already exist
emp.setdefault("bonus", 5000)    # added — key didn't exist
emp.setdefault("age", 99)        # NOT updated — key already exists
print("setdefault()  :", emp)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Removing Items

# COMMAND ----------

# ── Removing Items ────────────────────────────────────────────────
emp = {
    "name"       : "Alice",
    "age"        : 25,
    "city"       : "Bangalore",
    "department" : "Engineering",
    "salary"     : 85000
}

# pop() — removes by key and RETURNS the value
salary = emp.pop("salary")
print("Popped salary :", salary)        # 85000
print("After pop     :", emp)

# ❌ pop() on missing key raises KeyError
try:
    emp.pop("bonus")
except KeyError as e:
    print("Pop error     :", e)

# ✅ pop() with default — no error
result = emp.pop("bonus", 0)
print("Pop default   :", result)        # 0

# popitem() — removes and returns the LAST inserted key-value pair
last_item = emp.popitem()
print("popitem()     :", last_item)     # ('department', 'Engineering')
print("After popitem :", emp)

# del — delete by key
del emp["city"]
print("After del     :", emp)

# ❌ del on missing key raises KeyError
try:
    del emp["phone"]
except KeyError as e:
    print("Del error     :", e)

# clear() — removes ALL items
emp.clear()
print("After clear   :", emp)           # {}

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Dictionary Methods
# MAGIC
# MAGIC | Method              | Description                                  |
# MAGIC |---------------------|----------------------------------------------|
# MAGIC | `keys()`            | Returns all keys                             |
# MAGIC | `values()`          | Returns all values                           |
# MAGIC | `items()`           | Returns all key-value pairs                  |
# MAGIC | `get(k, default)`   | Returns value for key, or default            |
# MAGIC | `update()`          | Adds or updates multiple key-value pairs     |
# MAGIC | `pop(k)`            | Removes key and returns its value            |
# MAGIC | `popitem()`         | Removes and returns last inserted pair       |
# MAGIC | `setdefault(k, v)`  | Adds key only if it doesn't exist            |
# MAGIC | `copy()`            | Returns a shallow copy                       |
# MAGIC | `clear()`           | Removes all items                            |
# MAGIC | `fromkeys()`        | Creates dict from keys with a default value  |

# COMMAND ----------

# DBTITLE 1,Tuples Sets Dictionaries Examples
# --- TUPLES ---
coords = (40.7128, -74.0060)   # NYC lat/lng — immutable config
lat, lng = coords              # unpacking
print(f"Lat={lat}, Lng={lng}")

# Named tuple — like a lightweight class
from collections import namedtuple
Pipeline = namedtuple('Pipeline', ['name', 'source', 'sink'])
p = Pipeline('sales_etl', 'SQL Server', 'ADLS Gen2')
print(p.name, p.source, p.sink)

# --- SETS ---
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
print("Union       :", set_a | set_b)
print("Intersection:", set_a & set_b)
print("Difference  :", set_a - set_b)
print("Symmetric   :", set_a ^ set_b)

# --- DICTIONARIES ---
employee = {"id": 101, "name": "Alice", "dept": "Data Engineering"}

# Safe access
print(employee.get("salary", "N/A"))  # default if missing

# Iterating
for k, v in employee.items():
    print(f"  {k}: {v}")

# Dict comprehension
squared = {k: k**2 for k in range(1, 6)}
print("Squared:", squared)

# Merging dicts (Python 3.9+)
defaults = {"retries": 3, "timeout": 60}
overrides = {"timeout": 120, "parallel": True}
config = defaults | overrides
print("Merged config:", config)

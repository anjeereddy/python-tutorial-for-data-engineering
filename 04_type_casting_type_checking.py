# Databricks notebook source
# DBTITLE 1,Type Casting & Type Checking
# MAGIC %md
# MAGIC ## 📌 4. Type Casting & Type Checking

# COMMAND ----------

# MAGIC %md
# MAGIC  **What is a Type Casting?**
# MAGIC   - Type casting is the process of converting a value from one data type to another.
# MAGIC
# MAGIC   **What is a Type Checking?**
# MAGIC   - Type checking lets you inspect or verify the data type of a variable at runtime.

# COMMAND ----------

# DBTITLE 1,Different type of Data types, How to identify data types of a variables
name       = "Alice"          # str
age        = 30               # int
salary     = 95_000.50        # float  (underscores for readability)
is_active  = True             # bool
empty_val  = None             # NoneType

print(name, type(name))
print(age, type(age))
print(salary, type(salary))
print(is_active, type(is_active))
print(empty_val, type(empty_val))

print(isinstance(name, str))

# COMMAND ----------

# DBTITLE 1,Type Casting Examples
x = '1'
print(type(x))
print(type(int(x)))

a = '1'
b = '1'
print(int(a) + int(b)) #2

f = '10.5'
print(float(f)) #str -> float

c = 'Z'
print(int(c))

# COMMAND ----------

# DBTITLE 1,Implicit vs Explicit Casting
# Implicit vs explicit casting
print(int("42"), float("3.14"), str(100), bool(0), bool("hello"))

# Common gotchas
try:
    int("3.14")           # ❌ can't go str->float->int directly
except ValueError as e:
    print("Error:", e)

print(int(float("3.14")))  # ✅ chain the cast

# Type checking
values = [42, 3.14, "hello", True, None, [1,2]]
for v in values:
    print(f"  {repr(v):15} isinstance(int)={isinstance(v, int)}  type={type(v).__name__}")

# Note: bool is a subclass of int!
print("\nbool subclass of int:", issubclass(bool, int))

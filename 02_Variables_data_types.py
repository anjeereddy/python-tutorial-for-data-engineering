# Databricks notebook source
# DBTITLE 1,Variables & Data Types Section
# MAGIC %md
# MAGIC ## 📌 2. Variables & Data Types

# COMMAND ----------

# DBTITLE 1,What is a Variable
# MAGIC %md
# MAGIC - **What is a Variable?**
# MAGIC   - A variable is a named storage location in a computer's memory to hold a piece of information.
# MAGIC   - Variables are containers for storing data values.
# MAGIC   - **Example:** `ex_var = 5`
# MAGIC   - When a variable is created, assigning a value is mandatory.
# MAGIC   - You can reassign a value to an existing variable.
# MAGIC     - **Example:**
# MAGIC       python
# MAGIC       ex_var = 5
# MAGIC       ex_var = 7

# COMMAND ----------

# DBTITLE 1,Variable Naming Rules
# MAGIC %md
# MAGIC
# MAGIC ### 📝 Python Variable Naming Rules & Best Practices
# MAGIC
# MAGIC - **Use meaningful names** — describe what the variable holds (e.g., `user_age`, `total_price`)
# MAGIC - **Can start with an underscore** (`_age`)
# MAGIC - **Cannot start with a number** (`9age` ❌)
# MAGIC - **Can contain only alphanumeric characters and underscores** (`A-z`, `0-9`, `_`)
# MAGIC - **Case sensitive** — `age`, `Age`, and `AGE` are different variables
# MAGIC - **Naming styles allowed:**
# MAGIC   - `camelCase` (`myFirstAge`)
# MAGIC   - `snake_case` (`my_first_age`)
# MAGIC   - `PascalCase` (`MyFirstAge`)
# MAGIC
# MAGIC #### Examples
# MAGIC
# MAGIC python
# MAGIC _age = 25                # OK
# MAGIC myFirstAge = 30          # OK
# MAGIC my_first_age = 35        # OK
# MAGIC 9age = 40                # ❌ Invalid: starts with number
# MAGIC 9 age = 45               # ❌ Invalid: space not allowed
# MAGIC $please.avoid!? = 50     # ❌ Invalid: special characters not allowed

# COMMAND ----------

# DBTITLE 1,Multiple Choice Question
# MAGIC %md
# MAGIC ### 📝 Multiple Choice: Good vs Bad Variable Names
# MAGIC
# MAGIC Which of the following is the **best way** to define a variable name for storing a user's age?
# MAGIC
# MAGIC A) `user_age`  
# MAGIC B) `9age`  
# MAGIC C) `UserAge!`  
# MAGIC D) `a`  
# MAGIC
# MAGIC **Answer:** A) `user_age`  
# MAGIC - Clear, descriptive, follows naming rules and best practices.

# COMMAND ----------

name = "Alice" #String
print(type(name))
name = "Bob" # String
print(type(name))
name = 23 # int
print(type(name))
name = True # boolean
print(type(name))
name = None # NoneType
print(type(name))

# COMMAND ----------



# COMMAND ----------

# DBTITLE 1,Primitive Types and Collections
# Primitive types
name       = "Alice"          # str
age        = 30               # int
salary     = 95_000.50        # float  (underscores for readability)
is_active  = True             # bool
empty_val  = None             # NoneType

for var, val in [("name",name),("age",age),("salary",salary),("is_active",is_active),("empty_val",empty_val)]:
    print(f"{var:12} = {repr(val):20}  type={type(val).__name__}")

print()

# Collections
my_list  = [1, 2, 3, 2, 1]           # ordered, mutable, duplicates OK
my_tuple = (10, 20, 30)              # ordered, IMMUTABLE
my_set   = {"a", "b", "a", "c"}      # unordered, unique
my_dict  = {"id": 1, "city": "NYC"}  # key-value pairs

print("List  :", my_list)
print("Tuple :", my_tuple)
print("Set   :", my_set,  "← duplicate 'a' removed")
print("Dict  :", my_dict)

# COMMAND ----------

# DBTITLE 1,Data Types Operations
# Same data types of int addition
x = 1
y = 1
print(x+y) #2
print("------------------------")

# Same data types of String addition
a = '1'
b = '2'
print(a+b) #12
print("------------------------")

# Addition of String and int
# print(x+a) # Error
print("------------------------")

# Addition of Float and int
salary = 34.56 #x = 1
print(x + salary) #35.56
print("------------------------")

# overwriting the values
z = 1
# 1, int
z = 'hello'
# hello, str
z = 3.14
print(z) # 3.14 # data-type -> float
print("------------------------")

# Assigning same values to multiple variables
a = b = c = 100

print("a:", a, "b:", b, "c:", c)
print("------------------------")

# Assigning different values to multiple variables in one line
x, y, z = 1, 2, 3
print("x:", x, "y:", y, "z:", z)
print("------------------------")

# Assigning same string to multiple variables
name1 = name2 = name3 = "Alice"
print("name1:", name1, "name2:", name2, "name3:", name3)
print("------------------------")

# Assigning same list to multiple variables (note: all refer to same object)
list1 = list2 = [1, 2, 3]
print("list1:", list1, "list2:", list2)
print("------------------------")

# Unpacking a collection into variables
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print("x:", x, "y:", y, "z:", z)
print("------------------------")

# COMMAND ----------

# DBTITLE 1,Variable Assignment Examples
# Hands-on: Variable assignment and printing

# 1. Assign a string to a variable and print it
x = "Python is awesome"
print(x)

# 2. Assign multiple strings to variables and print them together
x = "Python"
y = "is"
z = "awesome"
print(x, y, z) #Python,is,awesome #Python

# 3. Concatenate strings and print the result
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

# 4. Add two integers and print the result
x = 5
y = 10
print(x + y)

# 5. Try to add an integer and a string (will cause an error)
x = 5
y = "John"
# print(x + y)  # ❌ TypeError: unsupported operand types

# 6. Print an integer and a string together (comma separates them)
x = 5
y = "John"
print(x, y)

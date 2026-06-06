# Databricks notebook source
# DBTITLE 1,If / Elif / Else
# MAGIC %md
# MAGIC ## 📌 9. If / Elif / Else

# COMMAND ----------

# MAGIC %md
# MAGIC ### PYTHON CONDITIONALS: if, elif, else
# MAGIC
# MAGIC ### 1. BASIC STRUCTURE
# MAGIC
# MAGIC #### Syntax:
# MAGIC ####    if <condition>:
# MAGIC ####        <code if True>
# MAGIC ####    elif <another condition>:
# MAGIC ####        <code if this is True>
# MAGIC ####    else:
# MAGIC #### #       <code if none above matched>
# MAGIC
# MAGIC ### 2. if — only runs when condition is True
# MAGIC
# MAGIC age = 20
# MAGIC
# MAGIC if age >= 18:
# MAGIC     print("You are an adult")       # ✅ This runs
# MAGIC
# MAGIC if age < 10:
# MAGIC     print("You are a child")        # ❌ Skipped
# MAGIC
# MAGIC ### 3. if / else — two paths: True or False
# MAGIC
# MAGIC temperature = 35
# MAGIC
# MAGIC if temperature > 30:
# MAGIC     print("It's hot outside")       # ✅ Runs
# MAGIC else:
# MAGIC     print("It's cool outside")      # ❌ Skipped
# MAGIC
# MAGIC # Try flipping: temperature = 20 → else block runs
# MAGIC
# MAGIC ### 4. if / elif / else — multiple conditions, one match
# MAGIC
# MAGIC score = 75
# MAGIC
# MAGIC if score >= 90:
# MAGIC     print("Grade: A")
# MAGIC elif score >= 80:
# MAGIC     print("Grade: B")
# MAGIC elif score >= 70:
# MAGIC     print("Grade: C")               # ✅ Runs  (75 >= 70)
# MAGIC elif score >= 60:
# MAGIC     print("Grade: D")
# MAGIC else:
# MAGIC     print("Grade: F")
# MAGIC
# MAGIC # Python checks top → down and STOPS at first True condition
# MAGIC
# MAGIC ### 5. COMPARISON OPERATORS (used inside conditions)
# MAGIC
# MAGIC #   ==   equal to
# MAGIC #   !=   not equal to
# MAGIC #   >    greater than
# MAGIC #   <    less than
# MAGIC #   >=   greater than or equal to
# MAGIC #   <=   less than or equal to
# MAGIC
# MAGIC x = 10
# MAGIC
# MAGIC print(x == 10)   # True
# MAGIC print(x != 5)    # True
# MAGIC print(x > 15)    # False
# MAGIC print(x <= 10)   # True
# MAGIC
# MAGIC ### 6. LOGICAL OPERATORS — combine conditions
# MAGIC
# MAGIC #   and  → both must be True
# MAGIC #   or   → at least one must be True
# MAGIC #   not  → flips True/False
# MAGIC
# MAGIC age    = 25
# MAGIC income = 50000
# MAGIC
# MAGIC if age >= 18 and income >= 30000:
# MAGIC     print("Loan approved")          # ✅ Both True → runs
# MAGIC
# MAGIC if age < 18 or income > 100000:
# MAGIC     print("Special case")           # ❌ Both False → skipped
# MAGIC
# MAGIC if not age < 18:
# MAGIC     print("Not a minor")            # ✅ not False = True → runs
# MAGIC
# MAGIC ### 7. NESTED if — if inside another if
# MAGIC
# MAGIC username = "admin"
# MAGIC password = "1234"
# MAGIC
# MAGIC if username == "admin":
# MAGIC     if password == "1234":
# MAGIC         print("Login successful")   # ✅ Both match
# MAGIC     else:
# MAGIC         print("Wrong password")
# MAGIC else:
# MAGIC     print("Unknown user")
# MAGIC
# MAGIC ### 8. SHORTHAND — one-liner if/else (ternary)
# MAGIC
# MAGIC age = 20
# MAGIC status = "adult" if age >= 18 else "minor"
# MAGIC print(status)                       # adult
# MAGIC
# MAGIC # Same as:
# MAGIC # if age >= 18:
# MAGIC #     status = "adult"
# MAGIC # else:
# MAGIC #     status = "minor"
# MAGIC
# MAGIC ### 9. TRUTHY and FALSY values
# MAGIC
# MAGIC # These are considered FALSE (falsy):
# MAGIC #   0, 0.0, "", [], {}, None, False
# MAGIC
# MAGIC # Everything else is TRUE (truthy)
# MAGIC
# MAGIC name = ""
# MAGIC if name:
# MAGIC     print("Name provided")
# MAGIC else:
# MAGIC     print("Name is empty")          # ✅ "" is falsy
# MAGIC
# MAGIC items = [1, 2, 3]
# MAGIC if items:
# MAGIC     print("List has items")         # ✅ non-empty list is truthy
# MAGIC
# MAGIC ### 10. REAL EXAMPLE — Calculator using if/elif/else
# MAGIC
# MAGIC import sys
# MAGIC
# MAGIC sys.argv = ["calculator.py", "10", "+", "5"]
# MAGIC
# MAGIC num1 = float(sys.argv[1])
# MAGIC op   =       sys.argv[2]
# MAGIC num2 = float(sys.argv[3])
# MAGIC
# MAGIC if op == "+":
# MAGIC     result = num1 + num2
# MAGIC elif op == "-":
# MAGIC     result = num1 - num2
# MAGIC elif op == "*":
# MAGIC     result = num1 * num2
# MAGIC elif op == "/":
# MAGIC     if num2 == 0:                   # nested if inside elif
# MAGIC         result = "Error: Division by zero"
# MAGIC     else:
# MAGIC         result = num1 / num2
# MAGIC else:
# MAGIC     result = f"Unknown operator: {op}"
# MAGIC
# MAGIC print(f"{num1} {op} {num2} = {result}")   # 10.0 + 5.0 = 15.0
# MAGIC
# MAGIC ### 11. QUICK REFERENCE SUMMARY
# MAGIC
# MAGIC #   KEYWORD  │ PURPOSE
# MAGIC #   ─────────┼──────────────────────────────────────────────
# MAGIC #   if       │ First condition to check
# MAGIC #   elif     │ Next condition (only if previous was False)
# MAGIC #   else     │ Fallback when NO condition matched
# MAGIC #
# MAGIC #   RULES:
# MAGIC #   ✔ You can have MANY elif blocks
# MAGIC #   ✔ else is OPTIONAL
# MAGIC #   ✔ Only ONE block runs — the first matching one
# MAGIC #   ✔ Conditions evaluate top → bottom, stops at first True
# MAGIC #   ✔ Indentation (4 spaces) is MANDATORY in Python

# COMMAND ----------

# MAGIC %md
# MAGIC          ┌─────────────┐
# MAGIC          │  if cond1   │ ──True──▶ run block 1 ──┐
# MAGIC          └─────────────┘                          │
# MAGIC                 │ False                           │
# MAGIC          ┌─────────────┐                          │
# MAGIC          │ elif cond2  │ ──True──▶ run block 2 ──┤
# MAGIC          └─────────────┘                          │
# MAGIC                 │ False                           │
# MAGIC          ┌─────────────┐                          │
# MAGIC          │    else     │ ────────▶ run block 3 ──┤
# MAGIC          └─────────────┘                          │
# MAGIC                                                   ▼
# MAGIC                                             continue code

# COMMAND ----------

# Basic
facing = "west"
if facing == "north":
    print("North: Travel 50 Miles to reach your destination")
elif facing == "south":
    print("South: Travel 60 Miles to reach your destination")
elif facing == "east":
    print("East: Travel 30 Miles to reach your destination")
else:
    print("West: Travel 100 Miles to reach your destination")

# COMMAND ----------

# Basic
status_code = 404
if status_code == 200:
    print("OK")
elif status_code == 404:
    print("Not Found")
elif status_code == 500:
    print("Server Error")
else:
    print("Unknown status")

# COMMAND ----------

# Ternary (one-liner)
env = "dev"
log_level = "ERROR" if env == "prod" else "DEBUG"
print("Log level:", log_level)

def check_log_level():
    log_level = ""
    if env == "prod":
        log_level = "ERROR"
    else:
        log_level = "DEBUG"

    print(log_level)

check_log_level()

# COMMAND ----------

# DBTITLE 1,Conditional Statements Examples
# match-case (Python 3.10+ — like switch)
def describe_file(ext):
    match ext:
        case "csv":     return "Comma-separated values"
        case "parquet": return "Columnar storage format"
        case "json":    return "JSON document"
        case _:         return "Unknown format"

describe_file("xml")

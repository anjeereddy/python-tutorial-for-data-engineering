# Databricks notebook source
# DBTITLE 1,Section 21: Higher Order Functions
# MAGIC %md
# MAGIC ## 📌 21. Higher Order Functions

# COMMAND ----------

# DBTITLE 1,Higher Order Functions Examples
# Functions are first-class objects in Python
# A Higher-Order Function either takes a function as arg OR returns one

# --- map() — apply function to each element ---
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print("map (squared):", squared)

# Real-world: normalise column names from raw source
columns = [" Order ID ", "CUSTOMER_NAME", "sale Amount"]
clean   = list(map(lambda c: c.strip().lower().replace(" ", "_"), columns))
print("Cleaned cols :", clean)

# --- filter() — keep elements matching predicate ---
records = [
    {"id": 1, "status": "completed", "amount": 1500},
    {"id": 2, "status": "failed",    "amount": 0},
    {"id": 3, "status": "completed", "amount": 3200},
    {"id": 4, "status": "pending",   "amount": 800},
]

completed = list(filter(lambda r: r["status"] == "completed", records))
print("Completed records:", completed)

# --- reduce() — accumulate to single value ---
from functools import reduce
total = reduce(lambda acc, r: acc + r["amount"], completed, 0)
print("Total amount:", total)

# --- sorted() with key ---
sorted_by_amount = sorted(records, key=lambda r: r["amount"], reverse=True)
for r in sorted_by_amount:
    print(f"  id={r['id']} amount={r['amount']} status={r['status']}")

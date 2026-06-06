# Databricks notebook source
# DBTITLE 1,Section 22: Pure vs Impure Functions
# MAGIC %md
# MAGIC ## 📌 22. Pure vs Impure Functions

# COMMAND ----------

# DBTITLE 1,Pure vs Impure Functions Examples
# PURE — same input always gives same output, no side effects
def add(a, b):
    return a + b

def transform_row(row: dict) -> dict:
    """Pure: returns new dict, doesn't mutate input."""
    return {
        "id":     row["id"],
        "name":   row["name"].title(),
        "salary": round(row["salary"] * 1.10, 2)  # 10% raise
    }

original = {"id": 1, "name": "alice", "salary": 50000}
transformed = transform_row(original)
print("Original   :", original)      # unchanged
print("Transformed:", transformed)

# IMPURE — has side effects (modifies state, I/O, randomness)
import random
call_log = []

def log_and_fetch(url):           # side effect: appends to external list
    call_log.append(url)
    return f"data from {url}"

def get_random_sample(data, n):   # non-deterministic
    return random.sample(data, n)

log_and_fetch("https://api.example.com/orders")
log_and_fetch("https://api.example.com/customers")
print("Call log:", call_log)       # side effect is visible

# Best practice in data pipelines: keep transformation functions PURE,
# isolate side effects (I/O, logging) to the edges.

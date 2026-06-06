# Databricks notebook source
# DBTITLE 1,Functions Deep Dive
# MAGIC %md
# MAGIC ## 📌 11. Functions Deep Dive

# COMMAND ----------

# MAGIC %md
# MAGIC ###   PYTHON FUNCTIONS
# MAGIC # 
# MAGIC
# MAGIC A **function** is a reusable block of code that:
# MAGIC
# MAGIC - ✔ Performs a specific task  
# MAGIC - ✔ Runs only when called  
# MAGIC - ✔ Avoids repeating the same code  
# MAGIC - ✔ Makes code organized and readable  
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Without function — repeated code:**
# MAGIC python
# MAGIC print(2 + 3)
# MAGIC print(5 + 7)
# MAGIC print(10 + 4)
# MAGIC
# MAGIC
# MAGIC **With function — reusable:**
# MAGIC python
# MAGIC def add(a, b):
# MAGIC     return a + b
# MAGIC
# MAGIC print(add(2, 3))    # 5
# MAGIC print(add(5, 7))    # 12
# MAGIC print(add(10, 4))   # 14

# COMMAND ----------

def ret_multiple_val():
    first_name = "John"
    last_name = "alice"
    saluation = "Mr"
    return (saluation, first_name, last_name)

saluation, first_name, last_name = ret_multiple_val()
print(saluation)
print(first_name)
print(last_name)

# COMMAND ----------

# DBTITLE 1,Function Examples
# Basic function with type hints
def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting string."""
    return f"{greeting}, {name}!"

# print(greet("Alice"))
# print(greet("Bob", "Hi"))

# *args — variable positional arguments
def total_records(*counts):
    return sum(counts)
print("Total:", total_records(100, 250, 75, 300))

# **kwargs — variable keyword arguments
def create_pipeline(**config):
    for k, v in config.items():
        print(f"  {k}: {v}")

create_pipeline(name="etl_job", env="prod", schedule="daily", retries=3)

# Combining all parameter types
def run_job(job_name, *tables, env="dev", **options):
    print(f"Job: {job_name} | Tables: {tables} | Env: {env} | Options: {options}")

run_job("load_sales", "orders", "items", env="prod", parallel=True, timeout=300)

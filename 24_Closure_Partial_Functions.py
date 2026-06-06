# Databricks notebook source
# DBTITLE 1,Section 24: Closure Partial Functions
# MAGIC %md
# MAGIC ## 📌 24. Closure & Partial Functions

# COMMAND ----------

# DBTITLE 1,Closure Partial Functions Examples
# CLOSURE — inner function captures enclosing scope variable
def make_multiplier(factor):
    def multiply(x):
        return x * factor    # 'factor' is closed over
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))  # 10, 15

# Real use: configurable data filter factory
def status_filter(target_status):
    def filter_fn(record):
        return record["status"] == target_status
    return filter_fn

records = [
    {"id": 1, "status": "completed"},
    {"id": 2, "status": "failed"},
    {"id": 3, "status": "completed"},
]

get_completed = status_filter("completed")
print(list(filter(get_completed, records)))


# PARTIAL FUNCTIONS — freeze some arguments
from functools import partial

def log_message(level, pipeline, message):
    print(f"[{level}] {pipeline}: {message}")

# Create specialised loggers
error_log = partial(log_message, "ERROR", "sales_etl")
info_log  = partial(log_message, "INFO",  "sales_etl")

error_log("Connection timeout after 30s")
info_log("Loaded 15,000 records successfully")

# Databricks notebook source
# DBTITLE 1,Section 35: Functional Programming Tips
# MAGIC %md
# MAGIC ## 📌 35. Functional Programming Tips — Summary

# COMMAND ----------

# DBTITLE 1,Functional Programming Tips Examples
import itertools
from functools import lru_cache

# itertools — powerful lazy iterators
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# chain — flatten iterables
combined = list(itertools.chain([1,2,3], [4,5,6], [7,8,9]))
print("chain:", combined)

# groupby — group consecutive elements (must be sorted first!)
from itertools import groupby
employees = [("Data","Alice"),("Data","Charlie"),("Eng","Bob"),("HR","Diana")]
for dept, members in groupby(employees, key=lambda x: x[0]):
    print(f"  {dept}: {[m[1] for m in members]}")

# product — cartesian product (e.g. env × region combos)
envs    = ["dev", "prod"]
regions = ["eastus", "westeurope"]
for env, region in itertools.product(envs, regions):
    print(f"  Deploy {env} to {region}")

# lru_cache — memoization for expensive lookups
@lru_cache(maxsize=128)
def get_schema(table_name: str) -> dict:
    print(f"  [DB] Fetching schema for {table_name}...")
    schemas = {
        "orders":    {"id": "int", "amount": "float", "status": "str"},
        "customers": {"id": "int", "name": "str", "email": "str"},
    }
    return schemas.get(table_name, {})

print(get_schema("orders"))    # fetches from DB
print(get_schema("orders"))    # returns from cache — no DB call
print(get_schema("customers")) # fetches from DB
print("Cache info:", get_schema.cache_info())

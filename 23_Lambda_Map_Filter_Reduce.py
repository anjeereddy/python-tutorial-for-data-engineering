# Databricks notebook source
# DBTITLE 1,Section 23: Lambda Map Filter Reduce
# MAGIC %md
# MAGIC ## 📌 23. Lambda, Map, Filter, Reduce

# COMMAND ----------

# DBTITLE 1,Lambda Map Filter Reduce Examples
# Lambda — anonymous one-liner function
double = lambda x: x * 2
print(double(5))

# Multi-argument lambda
power = lambda base, exp: base ** exp
print(power(2, 10))

# Practical: sorting complex objects
employees = [
    {"name": "Charlie", "dept": "Eng",  "salary": 95000},
    {"name": "Alice",   "dept": "Data", "salary": 105000},
    {"name": "Bob",     "dept": "Data", "salary": 88000},
]

# Sort by dept, then salary desc
from operator import itemgetter
sorted_emps = sorted(employees, key=lambda e: (e["dept"], -e["salary"]))
for e in sorted_emps:
    print(f"  {e['dept']:6} | {e['name']:10} | ${e['salary']:,}")

# Chaining map + filter + reduce in a pipeline fashion
data = [" 10 ", "  ", "20", "abc", "30", ""]

from functools import reduce
result = reduce(
    lambda acc, x: acc + x,
    map(
        int,
        filter(
            lambda s: s.strip().isdigit(),
            map(str.strip, data)
        )
    ),
    0
)
print("\nSum of valid numbers:", result)

# Databricks notebook source
# DBTITLE 1,Section 25: Composition Callbacks Recursion
# MAGIC %md
# MAGIC ## 📌 25. Function Composition, Callbacks & Recursion

# COMMAND ----------

# DBTITLE 1,Composition Callbacks Recursion Examples
# FUNCTION COMPOSITION — pipe output of one into next
from functools import reduce as fred

def compose(*fns):
    """Right-to-left composition: compose(f, g, h)(x) = f(g(h(x)))"""
    return lambda x: fred(lambda v, f: f(v), reversed(fns), x)

strip    = str.strip
lower    = str.lower
to_snake = lambda s: s.replace(" ", "_")

normalise = compose(to_snake, lower, strip)
print(normalise("  Order Status  "))  # order_status

cols = [" Customer ID ", "FIRST NAME", "Sale Amount"]
print(list(map(normalise, cols)))


# CALLBACK FUNCTIONS — pass function to be called later
def run_pipeline(steps, on_success=None, on_error=None):
    try:
        for step in steps:
            step()
        if on_success:
            on_success()
    except Exception as e:
        if on_error:
            on_error(str(e))

run_pipeline(
    steps=[lambda: print("Extract"), lambda: print("Transform"), lambda: print("Load")],
    on_success=lambda: print("✅ Pipeline succeeded!"),
    on_error=lambda e: print(f"❌ Pipeline failed: {e}")
)


# RECURSIVE FUNCTIONS
def flatten_dict(d, parent_key="", sep="."):
    """Recursively flatten nested dict — common for JSON API responses."""
    items = {}
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, new_key, sep))
        else:
            items[new_key] = v
    return items

nested = {"customer": {"id": 1, "address": {"city": "NYC", "zip": "10001"}}, "amount": 500}
print(flatten_dict(nested))

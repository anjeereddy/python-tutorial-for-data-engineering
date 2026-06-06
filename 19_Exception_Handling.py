# Databricks notebook source
# DBTITLE 1,Section 19: Exception Handling
# MAGIC %md
# MAGIC ## 📌 19. Exception Handling

# COMMAND ----------

# DBTITLE 1,Exception Handling Examples
# Basic try/except/else/finally
def read_config(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Config not found at {path}, using defaults.")
        data = {"env": "dev"}
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}")
        data = {}
    else:
        print("Config loaded successfully.")   # runs only if no exception
    finally:
        print("Config read attempt done.")     # always runs
    return data

cfg = read_config("/tmp/config.json")
print(cfg)
read_config("/nonexistent/path.json")

# Custom exceptions
class PipelineError(Exception):
    """Base exception for pipeline errors."""
    pass

class SourceConnectionError(PipelineError):
    def __init__(self, source, reason):
        self.source = source
        super().__init__(f"Cannot connect to '{source}': {reason}")

class DataValidationError(PipelineError):
    def __init__(self, field, issue):
        super().__init__(f"Validation failed on '{field}': {issue}")

# Using custom exceptions
def connect_source(source_name, host):
    if not host.startswith("10.") and not host.endswith(".com"):
        raise SourceConnectionError(source_name, "Invalid host address")
    print(f"Connected to {source_name}")

try:
    connect_source("SalesDB", "bad_host_123")
except SourceConnectionError as e:
    print(f"ERROR: {e}")
except PipelineError as e:
    print(f"Pipeline issue: {e}")

# Re-raise with context
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError as e:
        raise ValueError(f"Cannot divide {a} by zero") from e

try:
    safe_divide(10, 0)
except ValueError as e:
    print("Caught:", e)
    print("Caused by:", e.__cause__)

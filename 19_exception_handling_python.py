# Databricks notebook source
# MAGIC %md
# MAGIC # Exception Handling in Python
# MAGIC
# MAGIC Exception handling allows your program to **gracefully respond to errors** instead of crashing.
# MAGIC In Databricks data pipelines, robust exception handling is critical — a single unhandled error
# MAGIC can silently corrupt data or fail an entire production job.
# MAGIC
# MAGIC **Topics covered:**
# MAGIC - `try / except` — basic error catching
# MAGIC - `try / except / else / finally` — full error control flow
# MAGIC - Catching multiple exceptions
# MAGIC - Raising exceptions manually
# MAGIC - Custom exception classes
# MAGIC - Exception handling in data pipelines
# MAGIC - Logging errors instead of printing

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1 — Basic try / except
# MAGIC
# MAGIC The simplest form of exception handling. Wrap risky code in `try` — if an error occurs,
# MAGIC Python jumps to the `except` block instead of crashing.

# COMMAND ----------

result = 10 / 0
print("After result")

# COMMAND ----------

# Example 1a: Without exception handling — this would crash
# result = 10 / 0   ← ZeroDivisionError: division by zero

# Example 1a: With try/except — handled gracefully
try:
    result = 10 / 0
except ZeroDivisionError: #Exception
    print("ERROR: Cannot divide by zero")
    result = None

print("Result:", result)

# COMMAND ----------

# Example 1b: Catching a wrong type operation
try:
    value = int("not_a_number")
except ValueError as e:
    print(f"ERROR: {e}")
    value = 0

print("Value:", value)

# COMMAND ----------

# Example 1c: Catching a missing key in a dictionary
patient = {"id": "P001", "name": "Alice", "age": 45}

try:
    ward = patient["ward"]          # key does not exist
except KeyError as e:
    print(f"ERROR: Missing key {e} in patient record")
    ward = "Unknown"

print("Ward:", ward)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2 — try / except / else / finally
# MAGIC
# MAGIC The full exception handling block has four parts:
# MAGIC
# MAGIC | Block | When it runs |
# MAGIC |---|---|
# MAGIC | `try` | Always — contains the risky code |
# MAGIC | `except` | Only when an exception is raised in try |
# MAGIC | `else` | Only when NO exception was raised |
# MAGIC | `finally` | Always — runs whether or not there was an error |

# COMMAND ----------

# Example 2: Full try/except/else/finally pattern
def read_patient_file(filepath):
    file = None# No reference to a file by default
    try:
        file = open(filepath, "r") # file = <_io.TextIOWrapper name='/tmp/sample.txt' mode='r' encoding='UTF-8'>
        #failure scenario
        #file = None
        content = file.read()

    except FileNotFoundError:
        print(f"[EXCEPT]  File not found: {filepath}")
        content = None

    else:
        # Runs only if try succeeded (no exception)
        print(f"[ELSE]    File read successfully — {len(content)} characters")

    finally:
        # Always runs — ideal for cleanup
        if file: # Which is not None
            file.close()
        print(f"[FINALLY] Cleanup complete for: {filepath}")

    return content


# Test with a valid file
with open("/tmp/sample.txt", "w") as f:
    f.write("patient data here")

print("--- Valid file ---")
read_patient_file("/tmp/sample.txt")

print("\n--- Missing file ---")
read_patient_file("/tmp/missing.txt")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3 — Catching Multiple Exceptions
# MAGIC
# MAGIC You can handle different exceptions differently — giving specific error messages
# MAGIC per failure type, or using a tuple to group exceptions that share the same handler.

# COMMAND ----------

# Example 3a: Separate except blocks for each exception type
def parse_age(value):
    try:
        age = int(value)
        result = 100 / age #100/0 # 
    except ValueError:
        print(f"ERROR: '{value}' is not a valid integer")
        return None
    except ZeroDivisionError:
        print("ERROR: Age cannot be zero")
        return None
    except TypeError:
        print(f"ERROR: Expected a string or number, got {type(value)}")
        return None
    except Exception:
        """
        Handle whatever needed
        """
    return result

print(parse_age("45"))       # valid
print(parse_age("abc"))      # ValueError
print(parse_age("0"))        # ZeroDivisionError
print(parse_age(None))       # TypeError

# COMMAND ----------

# Example 3b: Grouping exceptions with a tuple — same handler for both
def load_config(filepath):
    try:
        with open(filepath, "r") as f:
            import json
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"ERROR: Could not load config — {type(e).__name__}: {e}")
        return {}

config = load_config("/tmp/nonexistent_config.json")
print("Config:", config)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4 — The Exception Object (as e)
# MAGIC
# MAGIC Capturing the exception as `e` gives you access to the error message, type,
# MAGIC and traceback — essential for logging in production pipelines.

# COMMAND ----------

# Example 4: Inspect the exception object
import traceback

def risky_transform(data):
    try:
        result = [int(x) * 2 for x in ["10", "20", "abc", "40"]]
        return result
    except Exception as e:
        print(f"Exception type    : {type(e).__name__}")
        print(f"Exception message : {e}")
        print(f"Full traceback    :")
        traceback.print_exc()
        return []

# Pass a list with a bad value
output = risky_transform(["10", "20", "abc", "40"])
print("Output:", output)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5 — Raising Exceptions
# MAGIC
# MAGIC Use `raise` to throw an exception deliberately when input validation fails
# MAGIC or when a condition that should never happen is detected.

# COMMAND ----------

# Example 5a: raise to enforce business rules
def validate_patient_age(age): 
    if not isinstance(age, (int, float)):
        raise TypeError(f"Age must be a number, got {type(age).__name__}")
    if age < 0 or age > 130:
        raise ValueError(f"Age {age} is out of valid range (0–130)")
    return True

# Test valid age
try:
    validate_patient_age(45)
    print("Age 45 is valid")
except (TypeError, ValueError) as e:
    print(f"Validation failed: {e}")

# Test invalid age
try:
    validate_patient_age(-5)
except ValueError as e:
    print(f"Validation failed: {e}")

# Test wrong type
try:
    validate_patient_age("forty")
except TypeError as e:
    print(f"Validation failed: {e}")

# COMMAND ----------

# Example 5b: Re-raise an exception after logging it
def fetch_data(source):
    try:
        if source == "":
            raise ValueError("Source path cannot be empty")
        print(f"Fetching data from: {source}")
    except ValueError as e:
        print(f"[LOG] ValueError caught in fetch_data: {e}")
        raise   # re-raise so the caller knows it failed

try:
    fetch_data("")
except ValueError as e:
    print(f"[CALLER] Caught re-raised exception: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6 — Custom Exception Classes
# MAGIC
# MAGIC Create your own exception types by subclassing `Exception`.
# MAGIC Custom exceptions make your pipeline errors self-documenting and
# MAGIC easier to catch specifically without catching unrelated errors.

# COMMAND ----------

# Example 6: Custom exceptions for a data pipeline
class PipelineError(Exception):
    """Base class for all pipeline exceptions."""
    pass

class DataValidationError(PipelineError):
    """Raised when input data fails validation checks."""
    def __init__(self, field, value, reason):
        self.field  = field
        self.value  = value
        self.reason = reason
        super().__init__(f"Validation failed on '{field}': {reason} (got: {value!r})")

class SourceNotFoundError(PipelineError):
    """Raised when the data source path does not exist."""
    def __init__(self, path):
        self.path = path
        super().__init__(f"Data source not found: {path}")


# Use the custom exceptions
def ingest_record(record):
    if not record.get("patient_id"):
        raise DataValidationError("patient_id", record.get("patient_id"), "must not be null")
    if record.get("age", 0) > 130:
        raise DataValidationError("age", record["age"], "exceeds maximum value of 130")
    print(f"  Ingested: {record['patient_id']} — age {record['age']}")


records = [
    {"patient_id": "P001", "age": 45},
    {"patient_id": "",     "age": 30},    # bad — empty id
    {"patient_id": "P003", "age": 200},   # bad — impossible age
    {"patient_id": "P004", "age": 62},
]

for rec in records:
    try:
        ingest_record(rec)
    except DataValidationError as e:
        print(f"  SKIP [{e.field}] → {e.reason}")
    except PipelineError as e:
        print(f"  PIPELINE ERROR → {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7 — Exception Handling in a Real Pipeline Function
# MAGIC
# MAGIC Production pipelines need structured error handling: catch specific errors,
# MAGIC log them, count failures, and continue processing remaining records
# MAGIC rather than stopping at the first bad row.

# COMMAND ----------

import json
import os

def process_patient_batch(records):
    """
    Process a batch of patient records.
    Returns a summary dict with success/failure counts.
    """
    results = {
        "total":     len(records),
        "success":   0,
        "failed":    0,
        "errors":    []
    }

    for i, record in enumerate(records):
        try:
            # Validate required fields
            if "patient_id" not in record:
                raise DataValidationError("patient_id", None, "required field missing")

            age = int(record["age"])              # may raise ValueError
            if age < 0 or age > 130:
                raise DataValidationError("age", age, "out of valid range")

            # Simulate processing
            processed = {
                "patient_id": record["patient_id"],
                "age":        age,
                "status":     "processed"
            }
            results["success"] += 1

        except DataValidationError as e:
            results["failed"] += 1
            results["errors"].append({"row": i, "error": str(e)})

        except ValueError as e:
            results["failed"] += 1
            results["errors"].append({"row": i, "error": f"Type error — {e}"})

        except Exception as e:
            results["failed"] += 1
            results["errors"].append({"row": i, "error": f"Unexpected — {e}"})

    return results


# Run with a mixed batch of good and bad records
batch = [
    {"patient_id": "P001", "age": "45"},
    {"patient_id": "P002", "age": "62"},
    {"patient_id": "P003", "age": "abc"},   # bad age
    {"age": "38"},                           # missing patient_id
    {"patient_id": "P005", "age": "200"},   # age out of range
    {"patient_id": "P006", "age": "29"},
]

summary = process_patient_batch(batch)
print(f"Total    : {summary['total']}")
print(f"Success  : {summary['success']}")
print(f"Failed   : {summary['failed']}")
print(f"\nErrors:")
for err in summary["errors"]:
    print(f"  Row {err['row']}: {err['error']}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8 — Using logging Instead of print
# MAGIC
# MAGIC In production Databricks jobs, use the `logging` module instead of `print`.
# MAGIC Log messages appear in the Databricks driver logs and can be filtered by severity level.

# COMMAND ----------

import logging

# Configure the logger once at the top of your notebook or module
logging.basicConfig(
    level   = logging.DEBUG,
    format  = "%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("pipeline.exception_handling")


def safe_divide(a, b):
    try:
        result = a / b
        logger.info(f"Division successful: {a} / {b} = {result:.4f}")
        return result
    except ZeroDivisionError:
        logger.error(f"ZeroDivisionError: attempted {a} / {b}")
        return None
    except TypeError as e:
        logger.warning(f"TypeError in divide: {e}")
        return None


safe_divide(100, 4)
safe_divide(100, 0)
safe_divide(100, "x")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 9 — Assert Statements for Defensive Programming
# MAGIC
# MAGIC `assert` is a lightweight way to verify assumptions during development.
# MAGIC It raises `AssertionError` when the condition is False.
# MAGIC Use it to validate intermediate pipeline state.

# COMMAND ----------

def transform_records(df_records):
    """Transform a list of record dicts — asserts guard data quality."""

    # Assert the input is not empty
    assert len(df_records) > 0, "Input batch must not be empty"

    transformed = []
    for r in df_records:
        # Assert required columns are present
        assert "patient_id" in r, f"Missing patient_id in record: {r}"
        assert "age" in r,        f"Missing age in record: {r}"

        transformed.append({
            "patient_id": r["patient_id"].upper(),
            "age":        int(r["age"]),
            "age_group":  "Senior" if int(r["age"]) >= 60 else "Adult"
        })

    return transformed

# Valid batch
try:
    result = transform_records([
        {"patient_id": "p001", "age": "45"},
        {"patient_id": "p002", "age": "72"},
    ])
    for r in result:
        print(r)
except AssertionError as e:
    print(f"Assertion failed: {e}")

# Invalid — missing age field
print()
try:
    transform_records([{"patient_id": "p003"}])
except AssertionError as e:
    print(f"Assertion failed: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10 — Exception Handling with Spark & Databricks
# MAGIC
# MAGIC Spark operations throw Java exceptions wrapped in Python. Use `try/except`
# MAGIC around Spark actions (not transformations — those are lazy) to handle
# MAGIC schema mismatches, missing paths, and bad data gracefully.

# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql.utils import AnalysisException
from pyspark.sql.functions import col

# spark is pre-available in Databricks
# spark = SparkSession.builder.getOrCreate()

def safe_read_delta(path):
    """Read a Delta table safely — returns None on failure."""
    try:
        df = spark.read.format("delta").load(path)
        print(f"[OK]  Loaded {df.count()} rows from {path}")
        return df
    except AnalysisException as e:
        print(f"[ERR] AnalysisException — path may not exist: {path}")
        print(f"      Detail: {str(e)[:120]}")
        return None
    except Exception as e:
        print(f"[ERR] Unexpected Spark error: {type(e).__name__}: {e}")
        return None


def safe_schema_select(df, required_cols):
    """Select only required columns, catching missing column errors."""
    try:
        return df.select([col(c) for c in required_cols])
    except AnalysisException as e:
        missing = [c for c in required_cols if c not in df.columns]
        print(f"[ERR] Schema mismatch — missing columns: {missing}")
        return None


# Usage
df = safe_read_delta("/mnt/silver/patients")          # may not exist
if df is not None:
    df_slim = safe_schema_select(df, ["patient_id", "age", "ward"])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Quick Reference — Exception Hierarchy
# MAGIC
# MAGIC ```
# MAGIC BaseException
# MAGIC └── Exception
# MAGIC     ├── ValueError        — wrong value type or range
# MAGIC     ├── TypeError         — wrong data type passed
# MAGIC     ├── KeyError          — dict key not found
# MAGIC     ├── IndexError        — list index out of range
# MAGIC     ├── FileNotFoundError — file/path does not exist
# MAGIC     ├── ZeroDivisionError — division by zero
# MAGIC     ├── AttributeError    — object has no such attribute
# MAGIC     ├── ImportError       — module not found
# MAGIC     ├── RuntimeError      — general runtime failure
# MAGIC     └── Custom (your own) — subclass Exception
# MAGIC ```
# MAGIC
# MAGIC | Pattern | When to use |
# MAGIC |---|---|
# MAGIC | `try/except` | Catch and handle a specific error |
# MAGIC | `try/except/else` | Run code only when no error occurred |
# MAGIC | `try/finally` | Always clean up (close files, connections) |
# MAGIC | `raise` | Signal an error from your own validation logic |
# MAGIC | `raise ... from e` | Chain exceptions — preserve original cause |
# MAGIC | Custom exception | Give pipeline errors a meaningful name |
# MAGIC | `assert` | Validate assumptions during development |
# MAGIC | `logging.error()` | Record errors in production job logs |

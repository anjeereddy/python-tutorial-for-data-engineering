# Databricks notebook source
# DBTITLE 1,Section 29: PyTest Basics
# MAGIC %md
# MAGIC ## 📌 29. PyTest Basics

# COMMAND ----------

# DBTITLE 1,PyTest Examples
# pytest is run from terminal: pytest test_pipeline.py -v
# Here we demonstrate the patterns inline

# Functions to test
def transform_salary(salary: float, raise_pct: float) -> float:
    if raise_pct < 0:
        raise TypeError("Raise percentage cannot be negative")
    return round(salary * (1 + raise_pct / 100), 2)

def clean_name(name: str) -> str:
    return name.strip().title()

def validate_email(email: str) -> bool:
    return "@" in email and "." in email.split("@")[-1]

# --- Test functions (pytest discovers functions starting with test_) ---
def test_transform_salary_basic():
    res = transform_salary(50000, 10) # 50000 + 5000 = 55000.0
    assert res == 54000.0

def test_transform_salary_zero_raise():
    assert transform_salary(50000, 0) == 50000.0

def test_transform_salary_negative_raises():
    try:
        transform_salary(50000, -5)
        assert False, "Should have raised"
    except ValueError:
        pass
    except TypeError:
        pass

def test_clean_name():
    assert clean_name("  alice smith  ") == "Alice Smith"
    assert clean_name("BOB") == "Bob"

def test_validate_email():
    assert validate_email("alice@example.com") == True
    assert validate_email("notanemail") == False
    assert validate_email("missing@dot") == False

# Run all tests manually in notebook
test_functions = [
    test_transform_salary_basic,
    test_transform_salary_zero_raise,
    test_transform_salary_negative_raises,
    test_clean_name,
    test_validate_email,
]

passed = failed = 0
for test in test_functions:
    try:
        test()
        print(f"  ✅ PASSED: {test.__name__}")
        passed += 1
    except Exception as e:
        print(f"  ❌ FAILED: {test.__name__} — {e}")
        failed += 1

print(f"\nResults: {passed} passed, {failed} failed")

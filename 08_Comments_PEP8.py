# Databricks notebook source
# DBTITLE 1,Section 8: Comments & PEP 8
# MAGIC %md
# MAGIC ## 📌 8. Comments & PEP 8

# COMMAND ----------

# DBTITLE 1,Comments and PEP 8 Examples
# Single-line comment

"""
Multi-line / block comment (docstring style).
Used for module, class, and function documentation.
"""

# PEP 8 quick rules:
#   - 4 spaces indentation (no tabs)
#   - snake_case for variables/functions
#   - PascalCase for classes
#   - UPPER_CASE for constants
#   - max 79 chars per line
#   - 2 blank lines between top-level functions/classes

MAX_RETRIES = 3          # constant

def load_pipeline_data(source_path: str, batch_size: int = 1000) -> list:
    """Load data from source_path in batches.
    
    Args:
        source_path: Path to the data source.
        batch_size:  Number of records per batch.
    Returns:
        List of batched records.
    """
    return []  # placeholder

help(load_pipeline_data)

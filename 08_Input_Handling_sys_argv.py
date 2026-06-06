# Databricks notebook source
# DBTITLE 1,Input Handling — sys.argv
# MAGIC %md
# MAGIC ## 📌 7. Input Handling — sys.argv

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ### What is `sys.argv`?
# MAGIC
# MAGIC - `sys.argv` is a list in Python that contains the command-line arguments passed to a script.
# MAGIC - The first element, `sys.argv[0]`, is the script name.
# MAGIC - Subsequent elements are the arguments provided by the user.
# MAGIC
# MAGIC #### Example
# MAGIC
# MAGIC If you run:  
# MAGIC `python script.py arg1 arg2`
# MAGIC
# MAGIC Then:  
# MAGIC - `sys.argv[0]` → `"script.py"`
# MAGIC - `sys.argv[1]` → `"arg1"`
# MAGIC - `sys.argv[2]` → `"arg2"`
# MAGIC
# MAGIC `sys.argv` is commonly used to handle input parameters in scripts, such as pipeline names, environments, or dates.

# COMMAND ----------

# Example 1: Running a script with arguments
# Command: python script.py data_pipeline dev 2026-05-03
# sys.argv: ['script.py', 'data_pipeline', 'dev', '2026-05-03']

# Example 2: Running a script with fewer arguments
# Command: python script.py test_pipeline
# sys.argv: ['script.py', 'test_pipeline']

# Example 3: Running a script with multiple arguments
# Command: python script.py ingest_pipeline staging 2025-12-31 extra_arg
# sys.argv: ['script.py', 'ingest_pipeline', 'staging', '2025-12-31', 'extra_arg']

# COMMAND ----------

# DBTITLE 1,sys.argv Examples
import sys

# sys.argv simulated (in a real script you'd run: python script.py arg1 arg2)
print("Script name:", sys.argv[0])
print("All args:", sys.argv)

# Pattern used in data pipeline scripts
def parse_args(argv):
    """Parse pipeline arguments: pipeline_name environment date"""
    if len(argv) < 4:
        print("Usage: script.py <pipeline> <env> <date>")
        return None
    return {"pipeline": argv[1], "env": argv[2], "date": argv[3]}

# Simulate running: python etl.py sales_pipeline prod 2024-01-15
simulated_argv = ["etl.py", "sales_pipeline", "prod", "2024-01-15"]
args = parse_args(simulated_argv)
print("Parsed args:", args)

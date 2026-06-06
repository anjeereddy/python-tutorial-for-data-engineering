# Databricks notebook source
# DBTITLE 1,Section 33: PIP Virtual Environments
# MAGIC %md
# MAGIC ## 📌 33. PIP & PyPI + Virtual Environments

# COMMAND ----------

# DBTITLE 1,PIP Virtual Environments Examples
import subprocess, sys

# Show currently installed packages (top 20)
result = subprocess.run([sys.executable, "-m", "pip", "list", "--format=columns"],
                        capture_output=True, text=True)
print("Installed packages (first 20):")
for line in result.stdout.splitlines()[:22]:
    print(" ", line)

print()
print("""Virtual Environment Cheatsheet:
------------------------------------
# Create
python -m venv .venv

# Activate
source .venv/bin/activate          # Linux/Mac
.venv\\Scripts\\activate            # Windows

# Install from requirements.txt
pip install -r requirements.txt

# Freeze dependencies
pip freeze > requirements.txt

# Deactivate
deactivate

Example requirements.txt for Azure Data Engineering:
----------------------------------------------------
pandas==2.1.0
numpy==1.26.0
pyarrow==14.0.0
azure-storage-blob==12.19.0
azure-identity==1.15.0
azure-keyvault-secrets==4.7.0
sqlalchemy==2.0.23
pyodbc==5.0.1
great-expectations==0.18.0
pytest==7.4.0
flask==3.0.0
requests==2.31.0
""")

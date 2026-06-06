# Databricks notebook source
# DBTITLE 1,Section 20: DB Connection with Secure Password
# MAGIC %md
# MAGIC ## 📌 20. DB Connection with Secure Password
# MAGIC Simulated pattern — in real Azure use `azure-identity` with Managed Identity.

# COMMAND ----------

# DBTITLE 1,DB Connection Security Patterns
import os
import getpass
from contextlib import contextmanager

# Pattern 1: Environment variable (most common in pipelines)
os.environ["DB_PASSWORD"] = "super_secret_123"  # would be set in .env or Key Vault
password = os.environ.get("DB_PASSWORD")
print("Password from env:", "*" * len(password))

# Pattern 2: Context manager for connection lifecycle
@contextmanager
def db_connection(host, user, password):
    """Ensures connection is always closed, even on error."""
    conn = {"host": host, "user": user, "open": True}  # mock connection
    print(f"[DB] Opened connection to {host}")
    try:
        yield conn
    except Exception as e:
        print(f"[DB] Rolling back due to: {e}")
        raise
    finally:
        conn["open"] = False
        print(f"[DB] Closed connection to {host}")

with db_connection("myserver.database.windows.net", "admin", password) as conn:
    print(f"  Running queries on {conn['host']}")
    # simulate work
    result = [{"id": 1, "sales": 50000}]
    print("  Result:", result)

# Pattern 3: Azure Key Vault style (mock)
class KeyVaultClient:
    """Mock Azure Key Vault client."""
    _secrets = {"db-password": "kv_secret_xyz", "api-key": "abc123"}
    
    def get_secret(self, name):
        value = self._secrets.get(name)
        if not value:
            raise KeyError(f"Secret '{name}' not found in Key Vault")
        return value

kv = KeyVaultClient()
db_pwd = kv.get_secret("db-password")
print(f"Retrieved from KV: {'*' * len(db_pwd)}")

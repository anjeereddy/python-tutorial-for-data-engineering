# Databricks notebook source
# DBTITLE 1,Section 17: Instance Class Static Methods
# MAGIC %md
# MAGIC ## 📌 17. Instance vs Class vs Static Methods

# COMMAND ----------

# DBTITLE 1,Instance Class Static Methods Examples
class JobRunner:
    job_count = 0  # class-level state
    
    def __init__(self, job_id, script):
        self.job_id = job_id
        self.script = script
        JobRunner.job_count += 1
    
    # INSTANCE method — has access to self (instance state)
    def run(self):
        print(f"[Instance] Running job {self.job_id}: {self.script}")
    
    # CLASS method — has access to cls (class state), not instance
    @classmethod
    def from_dict(cls, data: dict):
        """Alternative constructor from a dict."""
        return cls(data["id"], data["script"])
    
    @classmethod
    def get_total_jobs(cls):
        return cls.job_count
    
    # STATIC method — no access to class or instance; utility function
    @staticmethod
    def validate_script(script: str) -> bool:
        return script.endswith(".py") or script.endswith(".sql")


# Instance method
j1 = JobRunner(1, "etl_sales.py")
j1.run()

# Class method (alternative constructor)
j2 = JobRunner.from_dict({"id": 2, "script": "transform_customers.sql"})
j2.run()

print("Total jobs:", JobRunner.get_total_jobs())

# Static method
for s in ["load.py", "clean.sql", "readme.txt"]:
    print(f"  '{s}' valid={JobRunner.validate_script(s)}")

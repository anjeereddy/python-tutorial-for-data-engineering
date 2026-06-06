# Databricks notebook source
# DBTITLE 1,Section 34: Scheduling Cron
# MAGIC %md
# MAGIC ## 📌 34. Scheduling — Cron Concepts & APScheduler

# COMMAND ----------

# DBTITLE 1,Scheduling Cron Examples
# Cron expression format:
# ┌──── minute (0-59)
# │ ┌─── hour (0-23)
# │ │ ┌── day of month (1-31)
# │ │ │ ┌─ month (1-12)
# │ │ │ │ ┌ day of week (0-6, Sun=0)
# │ │ │ │ │
# * * * * *

cron_examples = [
    ("0 2 * * *",   "Every day at 2:00 AM"),
    ("*/15 * * * *", "Every 15 minutes"),
    ("0 9 * * 1-5",  "Weekdays at 9:00 AM"),
    ("0 0 1 * *",    "1st of every month at midnight"),
    ("0 6,18 * * *", "Every day at 6AM and 6PM"),
    ("0 0 * * 0",    "Every Sunday midnight"),
]

print("CRON SCHEDULE REFERENCE:")
print(f"{'Expression':25} {'Meaning'}")
print("-" * 55)
for expr, desc in cron_examples:
    print(f"  {expr:23} {desc}")

print()

# APScheduler in-process scheduling
import time
try:
    from apscheduler.schedulers.background import BackgroundScheduler
    import datetime

    scheduler = BackgroundScheduler()
    results = []

    def pipeline_job():
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        results.append(f"Pipeline ran at {ts}")
        print(f"  ⚙ Job executed at {ts}")

    scheduler.add_job(pipeline_job, 'interval', seconds=1)
    scheduler.start()
    time.sleep(3)
    scheduler.shutdown()
    print("Scheduler results:", results)

except ImportError:
    print("apscheduler not installed. In Azure, use ADF triggers or Azure Functions timer.")

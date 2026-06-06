# Databricks notebook source
# DBTITLE 1,Section 28: Python Logging
# MAGIC %md
# MAGIC ## 📌 28. Python Logging

# COMMAND ----------

# DBTITLE 1,Python Logging Examples
import logging
import sys

# Basic setup
logging.basicConfig(
    level=logging.CRITICAL,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(sys.stdout),    # console
        logging.FileHandler("pipeline.log"),    # file
    ]
)

logger = logging.getLogger("sales_etl")

# Log levels: DEBUG < INFO < WARNING < ERROR < CRITICAL
logger.debug("Debug: variable dump for troubleshooting")
logger.info("Pipeline started — extracting from SQL Server")
logger.warning("Slow query detected (>10s), consider adding index")
logger.error("Failed to write batch 3 to ADLS")
logger.critical("Data corruption detected — halting pipeline!")

# Structured logging (great for Azure Monitor)
import json

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "time":    self.formatTime(record),
            "level":   record.levelname,
            "logger":  record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_data)

json_logger = logging.getLogger("json_pipeline")
json_logger.setLevel(logging.INFO)
h = logging.StreamHandler()
h.setFormatter(JsonFormatter())
json_logger.addHandler(h)
json_logger.propagate = False

json_logger.info("Batch processed")
try:
    1/0
except ZeroDivisionError:
    json_logger.error("Division error", exc_info=True)

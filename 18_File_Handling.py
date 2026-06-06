# Databricks notebook source
# DBTITLE 1,Section 18: File Handling
# MAGIC %md
# MAGIC ## 📌 18. File Handling

# COMMAND ----------

# MAGIC %md
# MAGIC ### What is File Handling?
# MAGIC
# MAGIC File handling is the ability of a program to create, read, update, and delete files stored on disk. In Python, this is done using the built-in `open()` function — no imports required for basic text files.
# MAGIC
# MAGIC You need file handling when you want to:
# MAGIC - Save program data so it survives after the program closes (persistence)
# MAGIC - Read configuration files, CSVs, logs, or user-provided data
# MAGIC - Write output reports, logs, or generated content to disk
# MAGIC - Process large data sets that do not fit in memory all at once
# MAGIC
# MAGIC File handling in Python is used to:
# MAGIC - Read data from files
# MAGIC - Write data into files
# MAGIC - Update existing files
# MAGIC - Process CSV/JSON/Text files
# MAGIC - Handle logs and reports
# MAGIC
# MAGIC #### Importance in Data Engineering
# MAGIC
# MAGIC File handling is crucial in Data Engineering because data often comes from:
# MAGIC - CSV files
# MAGIC - JSON files
# MAGIC - Log files
# MAGIC - Text files
# MAGIC - Parquet files

# COMMAND ----------

# MAGIC %md
# MAGIC ### Syntax of `open()`
# MAGIC
# MAGIC The `open()` function takes the file path and a mode string, and returns a file object. You interact with the file through that object's methods.
# MAGIC
# MAGIC python
# MAGIC f = open("filename.txt", "mode")
# MAGIC # Example: open("data.txt", "r")
# MAGIC
# MAGIC
# MAGIC **Most important modes:**
# MAGIC
# MAGIC - `"r"` — Read (default). The file must already exist. Cursor starts at the beginning.
# MAGIC - `"w"` — Write. Creates the file if it does not exist. If it does exist, it wipes all content first.
# MAGIC - `"a"` — Append. Creates the file if missing. If it exists, cursor is placed at the end — existing content is never deleted.
# MAGIC - `"x"` — Exclusive create. Fails with an error if the file already exists — safe for creating new files.
# MAGIC - `"rb"` / `"wb"` — Binary read/write. Used for images, PDFs, audio, etc.
# MAGIC
# MAGIC ⚠️ Caution: Using "w" on an existing file immediately destroys its content — there is no undo. Use "a" when you want to preserve what is already there.

# COMMAND ----------

# Anatomy of open() — basic signature
#   open(file, mode='r', encoding=None)

# Open for writing (creates file if not present)
f = open("demo.txt", "w", encoding="utf-8")
f.write("Hello!")
#An error occured and flow stopped
f.close()   # must close manually when not using 'with'

print("File created.")
print(f"Type of file object: {type(f)}")
print(f"Is closed: {f.closed}")

with open("demo.txt", "r", encoding="utf-8") as f:
    content = f.read()
display(content)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why always use `with`?
# MAGIC
# MAGIC Calling `open()` manually requires you to call `.close()` afterward.  
# MAGIC If your code crashes before reaching `.close()`, the file stays open — this can corrupt data or lock the file on Windows.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **The `with` statement is a context manager:**
# MAGIC - Guarantees the file is closed automatically when the indented block exits, whether the code ran cleanly or threw an exception.
# MAGIC - The file handle is only available inside the indented block.
# MAGIC - On exit (normal or via exception), Python calls `file.__exit__()` which closes the file.
# MAGIC - You never need to write `f.close()` when using `with`.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC > ✔️ **Rule of thumb:**  
# MAGIC > Always use `with open(...) as f:` in real code.  
# MAGIC > The only time to skip it is a one-liner REPL experiment.

# COMMAND ----------

# Comparing manual close vs with statement

# ❌ Risky: if an exception happens before .close(), file stays open
f = open("demo.txt", "w")
f.write("data")
print(f"File closed automatically: {f.closed}")
f.close()
print(f"File closed automatically: {f.closed}")

# ✓ Safe: 'with' closes automatically — even if write() raises an error
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("data")
# f is already closed here — confirmed below:
print(f"File closed automatically: {f.closed}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Writing Text to a File
# MAGIC
# MAGIC Use `open(name, "w")` to create (or overwrite) a file.  
# MAGIC The `.write()` method writes a string. It does **not** add a newline automatically — you must include `\n` yourself at the end of each line.
# MAGIC
# MAGIC **Key write methods on the file object:**
# MAGIC
# MAGIC - `f.write(string)` — writes one string, returns number of characters written
# MAGIC - `f.writelines(list)` — writes each item in a list; does **not** add newlines between them

# COMMAND ----------

# Writing a text file with multiple lines
with open("journal.txt", "w", encoding="utf-8") as f:
    f.write("Day 1: Started learning Python file I/O.\n")
    f.write("Day 2: Learned about modes r, w, and a.")
    f.write("Day 3: Practiced with context managers.\n")

print("journal.txt written successfully.")

# COMMAND ----------

Day 1: Started learning Python file I/O.
Day 2: Learned about modes r, w, and a.Day 3: Practiced with context managers.

# COMMAND ----------

["Day 1: Started learning Python file I/O.","Day 2: Learned about modes r, w, and a.","Day 3: Practiced with context managers."]

# COMMAND ----------

# MAGIC %md
# MAGIC ### Reading a File — Three Methods
# MAGIC
# MAGIC Once a file is written, open it with `"r"` mode to read. There are three common approaches, each suited to different needs:
# MAGIC
# MAGIC 1. **`f.read()`**  
# MAGIC    Loads the entire file into one big string.  
# MAGIC    *Simple but uses memory proportional to file size.*
# MAGIC
# MAGIC 2. **`f.readlines()`**  
# MAGIC    Returns a list where each element is one line (newline `\n` included).  
# MAGIC    *Good when you need indexed access.*
# MAGIC
# MAGIC 3. **Iterating directly over `f`**  
# MAGIC    Most memory-efficient; reads one line at a time without loading the whole file.  
# MAGIC    *Best for large files.*

# COMMAND ----------

# Method 1: read() — entire file as one string
with open("journal.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("--- read() ---")
print(content)

# Method 2: readlines() — list of strings (one per line)
with open("journal.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print(f"--- readlines() → {len(lines)} items ---")
print(lines[0].strip())   # .strip() removes the trailing \n

# Method 3: iterate line by line (memory-efficient)
print("--- line-by-line iteration ---")
with open("journal.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"  Line {i}: {line.strip()}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Appending Without Overwriting
# MAGIC
# MAGIC Mode `"a"` (append) is essential whenever you want to grow a file over time — log files, diaries, data collectors. It positions the cursor at the very end of the existing content, so new writes are always added after everything already there.
# MAGIC
# MAGIC `writelines()` accepts any iterable of strings and writes them all in one call. **Note:** it does *not* insert newlines between items — your strings must carry their own `\n` if you want line breaks.
# MAGIC
# MAGIC A common pattern: collect lines into a list during processing, then write them all at once with `writelines()`. This is faster than calling `write()` in a tight loop.

# COMMAND ----------

# Step 1 — create the file with initial tasks
initial_tasks = [
    "Buy groceries\n",
    "Read a chapter of a book\n",
    "Go for a 30-min walk\n",
]

with open("todo.txt", "w", encoding="utf-8") as f:
    f.writelines(initial_tasks)

print(f"Created todo.txt with {len(initial_tasks)} tasks.")

# Step 2 — append more tasks later (original tasks are untouched)
new_tasks = ["Call dentist\n", "Reply to emails\n"]

with open("todo.txt", "a", encoding="utf-8") as f:
    f.writelines(new_tasks)

print(f"Appended {len(new_tasks)} more tasks.")

# Step 3 — read everything back
with open("todo.txt", "r", encoding="utf-8") as f:
    all_tasks = f.readlines()

print(f"\nAll {len(all_tasks)} tasks:")
for i, task in enumerate(all_tasks, 1):
    print(f"  [{i}] {task.strip()}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Handling Errors with `try` / `except`
# MAGIC
# MAGIC In production code, many things can go wrong when working with files. Python raises specific exceptions you can catch and handle gracefully:
# MAGIC
# MAGIC - **FileNotFoundError** — the file path does not exist (raised on `"r"` mode)
# MAGIC - **PermissionError** — the OS denies read/write access to the file
# MAGIC - **IsADirectoryError** — the path points to a folder, not a file
# MAGIC - **UnicodeDecodeError** — the file bytes cannot be decoded with the given encoding
# MAGIC - **OSError** — a general catch-all for disk-full, broken pipe, and other I/O failures
# MAGIC
# MAGIC > Always catch the most specific exception first, then fall back to broader ones.  
# MAGIC > This gives you better error messages and control.
# MAGIC
# MAGIC ⚠️ **Avoid a bare `except:` with no exception type** — it silently swallows every error including keyboard interrupts and system exits, making bugs very hard to track down.

# COMMAND ----------

import os

def safe_read(filepath):
    """Read a file and return its content, or None on failure."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"  ✓ Read '{filepath}' ({len(content)} chars)")
        return content

    except FileNotFoundError:
        print(f"  ✗ Not found: '{filepath}'")
    except PermissionError:
        print(f"  ✗ Permission denied: '{filepath}'")
    except UnicodeDecodeError as e:
        print(f"  ✗ Encoding error in '{filepath}': {e}")
    except OSError as e:
        print(f"  ✗ OS error: {e}")
    return None

print("Testing safe_read():")
safe_read("todo.txt")       # exists — should succeed
safe_read("ghost.txt")      # does not exist — caught cleanly
safe_read("journal.txt")    # exists — should succeed

# COMMAND ----------

# MAGIC %md
# MAGIC ### Best Practices Recap
# MAGIC
# MAGIC - **Always use `with open(...) as f:`** — handles closing automatically and safely.
# MAGIC - **Always pass `encoding="utf-8"` explicitly** — OS defaults can cause surprises (especially on Windows).
# MAGIC - **Choose the right mode:**  
# MAGIC   - `"r"` to read  
# MAGIC   - `"w"` to create/overwrite  
# MAGIC   - `"a"` to grow  
# MAGIC   - `"x"` to create without risk of overwriting
# MAGIC - **Use `try` / `except` with specific exception types** — never a bare `except:`.
# MAGIC - **Prefer iterating over the file object directly for large files** — avoids loading everything into memory.
# MAGIC - **Use `os.path.exists()` or `os.path.isfile()` for pre-flight checks** when appropriate.
# MAGIC
# MAGIC **Next steps:**  
# MAGIC - Explore `pathlib.Path` (modern, object-oriented file paths)
# MAGIC - Use the `csv` module for spreadsheet-style files
# MAGIC - Use `json` for structured data serialization

# COMMAND ----------

# DBTITLE 1,File Handling Examples
import os
import json
import csv
from pathlib import Path

# Write text file
with open("/tmp/pipeline_log.txt", "w") as f:
    f.write("Pipeline started\n")
    f.write("Step 1: Extract\n")
    f.write("Step 2: Transform\n")
    f.write("Step 3: Load\n")

# Read text file
with open("/tmp/pipeline_log.txt", "r") as f:
    content = f.read()
print("Log file:\n", content)

# Append
with open("/tmp/pipeline_log.txt", "a") as f:
    f.write("Pipeline completed\n")

# Read line-by-line
with open("/tmp/pipeline_log.txt") as f:
    for i, line in enumerate(f, 1):
        print(f"  L{i}: {line.rstrip()}")

# JSON read/write
config = {"name": "etl_v2", "env": "prod", "batch_size": 1000}
with open("/tmp/config.json", "w") as f:
    json.dump(config, f, indent=2)

with open("/tmp/config.json") as f:
    loaded = json.load(f)
print("\nLoaded JSON:", loaded)

# CSV read/write
rows = [{"id": 1, "name": "Alice", "dept": "Data"},
        {"id": 2, "name": "Bob",   "dept": "Eng"}]

with open("/tmp/employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "dept"])
    writer.writeheader()
    writer.writerows(rows)

with open("/tmp/employees.csv") as f:
    for row in csv.DictReader(f):
        print(row)

# pathlib (modern approach)
p = Path("/tmp")
print("\n.txt files in /tmp:", list(p.glob("*.txt")))

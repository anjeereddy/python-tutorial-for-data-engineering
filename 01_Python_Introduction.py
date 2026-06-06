# Databricks notebook source
# DBTITLE 1,Python Complete Guide Title
# MAGIC %md
# MAGIC # 🐍 Python Complete Guide — All Concepts with Examples
# MAGIC
# MAGIC **Topics Covered:** Variables · Data Types · OOP · File Handling · Exceptions · Functional Programming · Pandas · Flask · REST API · PyTest · Logging · and more!
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,Why Programming & Python
# MAGIC %md
# MAGIC ## 📌 1. Why Programming & Python?
# MAGIC Python is **interpreted**, **dynamically typed**, and **multi-paradigm** (procedural, OOP, functional).
# MAGIC It dominates data engineering, ML, automation, and web backends.

# COMMAND ----------

# DBTITLE 1,The Zen of Python
# Python's philosophy in one import
import this  # The Zen of Python

# COMMAND ----------

# DBTITLE 1,Advantages of Python
# MAGIC %md
# MAGIC ### 📌 Advantages of python
# MAGIC - Automation (read files, delete/load data in tables)
# MAGIC - Data processing, Data Science, Data Analysis
# MAGIC - Build web apps and mobile apps

# COMMAND ----------

# DBTITLE 1,Pure Python Capabilities
# MAGIC %md
# MAGIC ## What Pure Python Can Handle
# MAGIC - Reading files, writing files
# MAGIC - Small data transformations (loops, dicts, lists)
# MAGIC - Simple API calls
# MAGIC - Scripts under a few hundred MBs of data
# MAGIC
# MAGIC ## Where Pure Python Breaks Down
# MAGIC - File larger than your machine's RAM → crashes
# MAGIC - 10 pipeline steps depending on each other → no management
# MAGIC - A step fails midway → no retry, no alert
# MAGIC - Need to run on a schedule → manual effort
# MAGIC - Multiple data sources (S3, Kafka, DB) → no built-in connectors
# MAGIC - Data quality checks → you write everything from scratch

# COMMAND ----------

# DBTITLE 1,PySpark Overview
# MAGIC %md
# MAGIC ## PySpark — When Data is Too Big for One Machine
# MAGIC
# MAGIC **Problem Python has:**
# MAGIC - Runs on single machine, limited by RAM and CPU
# MAGIC
# MAGIC **What PySpark adds:**
# MAGIC - Distributes data across a cluster automatically
# MAGIC - Splits files into partitions — each node processes a chunk
# MAGIC - Fault tolerance — if one node fails, retries that partition only
# MAGIC - Lazy evaluation — builds full execution plan (DAG) before running
# MAGIC - Reads natively from S3, HDFS, Delta Lake, Kafka
# MAGIC
# MAGIC **When to use PySpark over Python:**
# MAGIC - Data > 1GB or growing
# MAGIC - Need distributed joins, aggregations
# MAGIC - Running on Databricks / EMR / Dataproc clusters
# MAGIC
# MAGIC **Key concept — Lazy Evaluation:**
# MAGIC - df.filter() → nothing runs
# MAGIC - df.groupBy() → nothing runs
# MAGIC - df.show() → NOW Spark optimizes and executes everything

# COMMAND ----------

# DBTITLE 1,Python Architecture
# MAGIC %md
# MAGIC # Python Architecture
# MAGIC > Understanding how Python works internally —
# MAGIC > from the code you write to the instructions your machine executes
# MAGIC
# MAGIC ## Python Architecture — Big Picture
# MAGIC
# MAGIC Your Python Code (.py file)
# MAGIC         ↓
# MAGIC [ Python Interpreter ]
# MAGIC         ↓
# MAGIC [ Compiler → Bytecode (.pyc) ]
# MAGIC         ↓
# MAGIC [ Python Virtual Machine (PVM) ]
# MAGIC         ↓
# MAGIC [ Machine Execution → Output ]
# MAGIC
# MAGIC ## Key Idea
# MAGIC - Python is an **interpreted language**
# MAGIC - Your code is never directly converted to machine code
# MAGIC - It goes through layers — Source → Bytecode → PVM → Output
# MAGIC - The PVM is the engine that actually runs your program
# MAGIC
# MAGIC ## Layer 1 — Source Code (.py file)
# MAGIC
# MAGIC - This is what YOU write
# MAGIC - Plain text file with .py extension
# MAGIC - Contains your logic, functions, classes, imports
# MAGIC - Human readable — Python syntax
# MAGIC
# MAGIC ## Example
# MAGIC ```python
# MAGIC def add(a, b):
# MAGIC     return a + b
# MAGIC
# MAGIC print(add(3, 5))
# MAGIC ```
# MAGIC
# MAGIC - At this stage nothing has executed yet
# MAGIC - Just instructions waiting to be processed
# MAGIC
# MAGIC ## Layer 2 — Compiler → Bytecode (.pyc)
# MAGIC
# MAGIC - When you run a .py file, Python first **compiles** it to Bytecode
# MAGIC - Bytecode is a lower-level, platform-independent set of instructions
# MAGIC - Stored in __pycache__ folder as .pyc files
# MAGIC - NOT machine code — still needs PVM to run it
# MAGIC - Happens automatically — you don't do this manually
# MAGIC
# MAGIC ## Why Bytecode?
# MAGIC - Faster to execute than raw source code
# MAGIC - If .pyc already exists and source hasn't changed → skips compilation
# MAGIC - Platform independent — same .pyc runs on Windows, Mac, Linux
# MAGIC
# MAGIC ## Key Point
# MAGIC - Java does the same thing → compiles to .class bytecode
# MAGIC - Python bytecode runs on PVM
# MAGIC - Java bytecode runs on JVM
# MAGIC
# MAGIC ## Layer 3 — Python Virtual Machine (PVM)
# MAGIC
# MAGIC - The PVM is the **heart of Python**
# MAGIC - It reads bytecode instructions one by one and executes them
# MAGIC - Also called the Python Runtime or Interpreter loop
# MAGIC - Manages: memory, execution, object creation, garbage collection
# MAGIC
# MAGIC ## What PVM handles:
# MAGIC - Executing bytecode line by line
# MAGIC - Managing the call stack (which function is running)
# MAGIC - Memory allocation for variables and objects
# MAGIC - Reference counting for garbage collection
# MAGIC - Exception handling
# MAGIC - Importing modules
# MAGIC
# MAGIC ## Key Point
# MAGIC - PVM is written in C (for CPython — the standard Python)
# MAGIC - This is why Python can call C libraries at full C speed
# MAGIC - numpy, pandas internals run in C — PVM bridges Python to C
# MAGIC
# MAGIC ## Python Implementations — Different "Engines"
# MAGIC
# MAGIC The language (syntax, rules) is always Python.
# MAGIC But the ENGINE that runs it can differ:
# MAGIC
# MAGIC | Implementation | Written In | Best For |
# MAGIC |---|---|---|
# MAGIC | CPython | C | Default, most widely used |
# MAGIC | Jython | Java | Runs on JVM, integrates with Java |
# MAGIC | IronPython | C# | Runs on .NET |
# MAGIC | PyPy | Python/RPython | Faster execution via JIT compiler |
# MAGIC | MicroPython | C | Runs on microcontrollers / IoT |
# MAGIC
# MAGIC ## In Data Engineering:
# MAGIC - Databricks → CPython
# MAGIC - PySpark → CPython calling JVM (Scala/Java) under the hood
# MAGIC - Most production systems → CPython

# COMMAND ----------

# DBTITLE 1,PEP 8 Style Guide
# MAGIC %md
# MAGIC ## PEP 8 – Style Guide for Python Code
# MAGIC https://peps.python.org/pep-0008/

# COMMAND ----------

# DBTITLE 1,Python + PySpark Architecture in Databricks
# MAGIC %md
# MAGIC ## Python + PySpark Architecture in Databricks
# MAGIC
# MAGIC Your PySpark Python Code
# MAGIC         ↓
# MAGIC [ CPython Interpreter ]
# MAGIC         ↓
# MAGIC [ Py4J Bridge ]          ← connects Python to Java
# MAGIC         ↓
# MAGIC [ JVM — Spark Core ]     ← actual computation happens here
# MAGIC         ↓
# MAGIC [ Spark Executors across cluster nodes ]
# MAGIC         ↓
# MAGIC [ Results sent back via Py4J → Python ]
# MAGIC
# MAGIC ## Key Points:
# MAGIC - Python is the interface — you write PySpark in Python
# MAGIC - JVM is the engine — Spark runs on Java/Scala under the hood
# MAGIC - Py4J is the bridge — translates Python calls to JVM calls
# MAGIC - Data stays on JVM — never moves to Python memory (avoids GIL, memory issues)
# MAGIC - Exception: UDFs (User Defined Functions) — data moves to Python → slow
# MAGIC   → Always prefer built-in Spark functions over Python UDFs

# COMMAND ----------

# DBTITLE 1,Python Execution Model Summary
# MAGIC %md
# MAGIC ## Python Execution Model — Full Summary
# MAGIC
# MAGIC Step 1: You write source code → file.py
# MAGIC Step 2: Python compiler converts to Bytecode → __pycache__/file.pyc
# MAGIC Step 3: PVM reads and executes bytecode instruction by instruction
# MAGIC Step 4: Memory manager allocates objects on the heap
# MAGIC Step 5: Reference counting tracks when to free memory
# MAGIC Step 6: Garbage collector cleans up circular references
# MAGIC
# MAGIC ## Architecture Layers Recap:
# MAGIC
# MAGIC | Layer | Component | Role |
# MAGIC |---|---|---|
# MAGIC | 1 | Source Code (.py) | What you write |
# MAGIC | 2 | Compiler | Converts to bytecode |
# MAGIC | 3 | Bytecode (.pyc) | Platform-independent instructions |
# MAGIC | 4 | PVM | Executes bytecode |
# MAGIC | 5 | Memory Manager | Allocates / frees heap memory |
# MAGIC | 6 | GC | Cleans circular references |
# MAGIC | 7 | OS / Hardware | Final execution |
# MAGIC
# MAGIC ## In Databricks context:
# MAGIC - Python layer → writes logic
# MAGIC - PySpark → sends work to JVM via Py4J
# MAGIC - JVM → distributes across cluster
# MAGIC - Delta Lake → stores results with ACID guarantees

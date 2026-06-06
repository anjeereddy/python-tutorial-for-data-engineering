# Databricks notebook source
# DBTITLE 1,Loops in Python
# MAGIC %md
# MAGIC ## 📌 10. Loops in Python

# COMMAND ----------

# MAGIC %md
# MAGIC for LOOP                          while LOOP
# MAGIC
# MAGIC   sequence = [A, B, C]             count = 0
# MAGIC        │                                │
# MAGIC        ▼                                ▼
# MAGIC   ┌─────────────┐                 ┌─────────────┐
# MAGIC   │  item = A   │                 │  count < 5? │──False──▶ EXIT
# MAGIC   │  run block  │                 └─────────────┘
# MAGIC   └─────────────┘                       │ True
# MAGIC        │                                ▼
# MAGIC   ┌─────────────┐                 ┌─────────────┐
# MAGIC   │  item = B   │                 │  run block  │
# MAGIC   │  run block  │                 │  count += 1 │
# MAGIC   └─────────────┘                 └─────────────┘
# MAGIC        │                                │
# MAGIC   ┌─────────────┐                       └────────▶ (back to check)
# MAGIC   │  item = C   │
# MAGIC   │  run block  │
# MAGIC   └─────────────┘
# MAGIC        │
# MAGIC       EXIT

# COMMAND ----------

# MAGIC %md
# MAGIC # ============================================================
# MAGIC #   PYTHON LOOPS: for and while
# MAGIC # ============================================================
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 1. WHAT IS A LOOP?
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # A loop repeats a block of code multiple times
# MAGIC # instead of writing the same code over and over.
# MAGIC
# MAGIC # Without loop:
# MAGIC print("Hello")
# MAGIC print("Hello")
# MAGIC print("Hello")
# MAGIC
# MAGIC # With loop:
# MAGIC for i in range(3):
# MAGIC     print("Hello")          # prints 3 times — same result!
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 2. for LOOP — repeats a fixed number of times
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # Syntax:
# MAGIC #   for <variable> in <sequence>:
# MAGIC #       <code to repeat>
# MAGIC
# MAGIC # ── Loop over a range of numbers ────────────────────────────
# MAGIC for i in range(5):
# MAGIC     print(i)                # 0, 1, 2, 3, 4
# MAGIC                             # range(5) = [0, 1, 2, 3, 4]
# MAGIC
# MAGIC # ── range(start, stop) ──────────────────────────────────────
# MAGIC for i in range(1, 6):
# MAGIC     print(i)                # 1, 2, 3, 4, 5
# MAGIC
# MAGIC # ── range(start, stop, step) ────────────────────────────────
# MAGIC for i in range(0, 10, 2):
# MAGIC     print(i)                # 0, 2, 4, 6, 8  (step by 2)
# MAGIC
# MAGIC for i in range(10, 0, -1):
# MAGIC     print(i)                # 10, 9, 8 ... 1 (count down)
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 3. for LOOP — over a list
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC fruits = ["apple", "banana", "cherry"]
# MAGIC
# MAGIC for fruit in fruits:
# MAGIC     print(fruit)            # apple, banana, cherry
# MAGIC
# MAGIC # ── Loop with index using enumerate() ───────────────────────
# MAGIC for index, fruit in enumerate(fruits):
# MAGIC     print(index, fruit)
# MAGIC # 0 apple
# MAGIC # 1 banana
# MAGIC # 2 cherry
# MAGIC
# MAGIC # ── Loop over a string ──────────────────────────────────────
# MAGIC for letter in "Python":
# MAGIC     print(letter)           # P, y, t, h, o, n (one per line)
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 4. while LOOP — repeats while condition is True
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # Syntax:
# MAGIC #   while <condition>:
# MAGIC #       <code to repeat>
# MAGIC
# MAGIC count = 0
# MAGIC
# MAGIC while count < 5:
# MAGIC     print(count)            # 0, 1, 2, 3, 4
# MAGIC     count += 1              # ⚠️ ALWAYS update — or infinite loop!
# MAGIC
# MAGIC # ── Countdown example ───────────────────────────────────────
# MAGIC n = 5
# MAGIC while n > 0:
# MAGIC     print(f"T-minus {n}")
# MAGIC     n -= 1
# MAGIC print("Liftoff! 🚀")
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 5. break — exit the loop early
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # Stops the loop immediately when condition is met
# MAGIC
# MAGIC for i in range(10):
# MAGIC     if i == 5:
# MAGIC         break               # stops when i hits 5
# MAGIC     print(i)                # 0, 1, 2, 3, 4
# MAGIC
# MAGIC # ── break in while ──────────────────────────────────────────
# MAGIC count = 0
# MAGIC while True:                 # runs forever...
# MAGIC     print(count)
# MAGIC     count += 1
# MAGIC     if count == 3:
# MAGIC         break               # ...until break exits it
# MAGIC                             # prints 0, 1, 2
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 6. continue — skip current iteration, keep looping
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # Jumps to the next iteration without finishing current one
# MAGIC
# MAGIC for i in range(6):
# MAGIC     if i == 3:
# MAGIC         continue            # skips 3
# MAGIC     print(i)                # 0, 1, 2, 4, 5
# MAGIC
# MAGIC # ── Skip even numbers ───────────────────────────────────────
# MAGIC for i in range(10):
# MAGIC     if i % 2 == 0:
# MAGIC         continue            # skip even
# MAGIC     print(i)                # 1, 3, 5, 7, 9 (odd only)
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 7. else IN LOOPS — runs when loop finishes normally
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # else runs only if loop was NOT stopped by break
# MAGIC
# MAGIC for i in range(5):
# MAGIC     print(i)
# MAGIC else:
# MAGIC     print("Loop finished!")         # ✅ runs — no break hit
# MAGIC
# MAGIC # ── else is skipped when break fires ────────────────────────
# MAGIC for i in range(5):
# MAGIC     if i == 3:
# MAGIC         break
# MAGIC     print(i)
# MAGIC else:
# MAGIC     print("This won't print")       # ❌ skipped — break was hit
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 8. NESTED LOOPS — loop inside a loop
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # Outer loop runs, and for each iteration inner loop completes fully
# MAGIC
# MAGIC for i in range(1, 4):               # outer: 1, 2, 3
# MAGIC     for j in range(1, 4):           # inner: 1, 2, 3
# MAGIC         print(f"{i} x {j} = {i*j}")
# MAGIC     print("---")
# MAGIC
# MAGIC # ── Multiplication table ─────────────────────────────────────
# MAGIC for i in range(1, 6):
# MAGIC     for j in range(1, 6):
# MAGIC         print(f"{i*j:3}", end="")   # :3 = fixed width of 3
# MAGIC     print()                         # new line after each row
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 9. COMMON LOOP PATTERNS
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC # ── Sum of numbers ──────────────────────────────────────────
# MAGIC total = 0
# MAGIC for i in range(1, 6):
# MAGIC     total += i
# MAGIC print(f"Sum 1–5 = {total}")         # 15
# MAGIC
# MAGIC # ── Collect items into a list ───────────────────────────────
# MAGIC squares = []
# MAGIC for i in range(1, 6):
# MAGIC     squares.append(i ** 2)
# MAGIC print(squares)                      # [1, 4, 9, 16, 25]
# MAGIC
# MAGIC # ── List comprehension (shorthand) ──────────────────────────
# MAGIC squares = [i ** 2 for i in range(1, 6)]
# MAGIC print(squares)                      # [1, 4, 9, 16, 25]
# MAGIC
# MAGIC # ── Find an item ────────────────────────────────────────────
# MAGIC names = ["Alice", "Bob", "Charlie"]
# MAGIC target = "Bob"
# MAGIC
# MAGIC for name in names:
# MAGIC     if name == target:
# MAGIC         print(f"Found: {name}")
# MAGIC         break
# MAGIC else:
# MAGIC     print("Not found")
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 10. REAL EXAMPLE — Calculator that loops until user quits
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC import sys
# MAGIC
# MAGIC operations = [
# MAGIC     ["calculator.py", "10", "+",  "5"],
# MAGIC     ["calculator.py", "20", "-",  "8"],
# MAGIC     ["calculator.py", "6",  "*",  "7"],
# MAGIC     ["calculator.py", "15", "/",  "3"],
# MAGIC     ["calculator.py", "10", "/",  "0"],   # division by zero
# MAGIC     ["calculator.py", "quit", "", ""],     # exit signal
# MAGIC ]
# MAGIC
# MAGIC for args in operations:
# MAGIC     sys.argv = args
# MAGIC
# MAGIC     if sys.argv[1] == "quit":
# MAGIC         print("Goodbye! 👋")
# MAGIC         break                             # exits the loop
# MAGIC
# MAGIC     num1 = float(sys.argv[1])
# MAGIC     op   =       sys.argv[2]
# MAGIC     num2 = float(sys.argv[3])
# MAGIC
# MAGIC     if op == "+":   result = num1 + num2
# MAGIC     elif op == "-": result = num1 - num2
# MAGIC     elif op == "*": result = num1 * num2
# MAGIC     elif op == "/":
# MAGIC         if num2 == 0:
# MAGIC             print("Error: Division by zero — skipping")
# MAGIC             continue                      # skip, go to next
# MAGIC         result = num1 / num2
# MAGIC     else:
# MAGIC         print(f"Unknown operator: {op} — skipping")
# MAGIC         continue
# MAGIC
# MAGIC     print(f"{num1} {op} {num2} = {result}")
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 11. for vs while — when to use which?
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC #   USE for WHEN:                   USE while WHEN:
# MAGIC #   ─────────────────────────────   ──────────────────────────
# MAGIC #   You know how many times         You don't know how many
# MAGIC #   to repeat upfront               times to repeat
# MAGIC #
# MAGIC #   Looping over a list,            Waiting for user input,
# MAGIC #   string, or range                a condition to change,
# MAGIC #                                   or event to occur
# MAGIC #
# MAGIC #   Example:                        Example:
# MAGIC #   for i in range(10):             while user != "quit":
# MAGIC #   for item in list:               while not found:
# MAGIC
# MAGIC
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC # 12. QUICK REFERENCE SUMMARY
# MAGIC # ────────────────────────────────────────────────────────────
# MAGIC
# MAGIC #   KEYWORD    │ PURPOSE
# MAGIC #   ───────────┼────────────────────────────────────────────
# MAGIC #   for        │ Loop over a sequence (list, range, string)
# MAGIC #   while      │ Loop while a condition is True
# MAGIC #   break      │ Exit the loop immediately
# MAGIC #   continue   │ Skip to next iteration
# MAGIC #   else       │ Runs only if loop ended without break
# MAGIC #   range()    │ Generate a sequence of numbers
# MAGIC #   enumerate()│ Loop with index and value together
# MAGIC #
# MAGIC #   COMMON MISTAKES:
# MAGIC #   ⚠️  Forgetting to update counter in while → infinite loop
# MAGIC #   ⚠️  Off-by-one: range(5) = 0,1,2,3,4 (not 5!)
# MAGIC #   ⚠️  Modifying a list while looping over it

# COMMAND ----------

# ============================================================
#   PYTHON LOOPS: for and while
# ============================================================

# A loop repeats a block of code multiple times
# instead of writing the same code over and over.

# Without loop:
print("Hello")
print("Hello")
print("Hello")

# With loop — same result, cleaner code:
for i in range(3):
    print("Hello")

# COMMAND ----------

# ── for LOOP — repeats a fixed number of times ──────────────
# Syntax:
#   for <variable> in <sequence>:
#       <code to repeat>

# range(stop) → starts from 0
for i in range(5):
    print(i)                # 0, 1, 2, 3, 4

print("---")

# range(start, stop)
for i in range(1, 6):
    print(i)                # 1, 2, 3, 4, 5

print("---")

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)                # 0, 2, 4, 6, 8

print("---")

# Countdown using negative step
for i in range(10, 0, -1):
    print(i)                # 10, 9, 8 ... 1

# COMMAND ----------

# ── for LOOP over a list ─────────────────────────────────────
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)            # apple, banana, cherry

print("---")

# Loop with index using enumerate()
for index, fruit in enumerate(fruits):
    print(index, fruit)
# 0 apple
# 1 banana
# 2 cherry

print("---")

# Loop over a string (character by character)
for letter in "Python":
    print(letter)           # P, y, t, h, o, n

# COMMAND ----------

# ── while LOOP — repeats while condition is True ─────────────
# Syntax:
#   while <condition>:
#       <code to repeat>

count = 0

while count < 5:
    print(count)            # 0, 1, 2, 3, 4
    count += 1              # ⚠️ Always update — or infinite loop!

print("---")

# Countdown example
n = 5
while n > 0:
    print(f"T-minus {n}")
    n -= 1
print("Liftoff! 🚀")

# COMMAND ----------

# ── break — exit the loop early ──────────────────────────────
# Stops the loop immediately when a condition is met

# break in for loop
for i in range(10):
    if i == 5:
        break               # stops when i hits 5
    print(i)                # 0, 1, 2, 3, 4

print("---")

# break in while loop
count = 0
while True:                 # runs forever...
    print(count)
    count += 1
    if count == 3:
        break               # ...until break exits it
                            # prints 0, 1, 2

# COMMAND ----------

# ── continue — skip current iteration, keep looping ──────────
# Jumps to next iteration without finishing the current one

for i in range(6):
    if i == 3:
        continue            # skips 3
    print(i)                # 0, 1, 2, 4, 5

print("---")

# Skip even numbers — print odd only
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)                # 1, 3, 5, 7, 9

# COMMAND ----------

# ── else — runs only when loop finishes without break ────────

# else RUNS — no break was hit
for i in range(5):
    print(i)
else:
    print("Loop finished normally!")    # ✅ runs

print("---")

# else SKIPPED — break was hit
for i in range(5):
    if i == 3:
        break
    print(i)
else:
    print("This won't print")          # ❌ skipped

# COMMAND ----------

import sys

# ── Calculator that processes multiple operations ─────────────
operations = [
    ["calculator.py", "10", "+", "5" ],
    ["calculator.py", "20", "-", "8" ],
    ["calculator.py", "6",  "*", "7" ],
    ["calculator.py", "15", "/", "3" ],
    ["calculator.py", "10", "/", "0" ],   # division by zero
    ["calculator.py", "quit", "", ""  ],   # exit signal
]

for args in operations:
    sys.argv = args

    if sys.argv[1] == "quit":
        print("Goodbye! 👋")
        break                             # exit loop

    num1 = float(sys.argv[1])
    op   =       sys.argv[2]
    num2 = float(sys.argv[3])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero — skipping")
            continue                      # skip to next operation
        result = num1 / num2
    else:
        print(f"Unknown operator '{op}' — skipping")
        continue

    print(f"{num1} {op} {num2} = {result}")

# COMMAND ----------

# ════════════════════════════════════════════════════════════
#   QUICK REFERENCE
# ════════════════════════════════════════════════════════════
#
#   KEYWORD     │ PURPOSE
#   ────────────┼──────────────────────────────────────────
#   for         │ Loop over a sequence (list, range, string)
#   while       │ Loop while a condition is True
#   break       │ Exit the loop immediately
#   continue    │ Skip to the next iteration
#   else        │ Runs only if loop ended WITHOUT break
#   range()     │ Generate a sequence of numbers
#   enumerate() │ Loop with both index and value
#
# ════════════════════════════════════════════════════════════
#   for LOOP FLOW          │   while LOOP FLOW
#   ───────────────────────┼──────────────────────────────
#   sequence = [A, B, C]   │   count = 0
#        ↓                 │        ↓
#   item = A → run block   │   count < 5?──No──▶ EXIT
#        ↓                 │        │ Yes
#   item = B → run block   │        ▼
#        ↓                 │   run block
#   item = C → run block   │   count += 1
#        ↓                 │        ↓
#       EXIT               │   (back to check)
#
# ════════════════════════════════════════════════════════════
#   for vs while
# ════════════════════════════════════════════════════════════
#
#   USE for WHEN:               USE while WHEN:
#   ─────────────────────────   ────────────────────────────
#   Know the count upfront      Don't know count upfront
#   Loop over list/string       Wait for condition to change
#   Use range()                 User input / event driven
#
#   COMMON MISTAKES:
#   ⚠️  No counter update in while  → infinite loop
#   ⚠️  range(5) = 0,1,2,3,4        → not 5 items starting at 1
#   ⚠️  Modifying list while looping over it → unexpected results

# COMMAND ----------

# ── Pattern 1: Sum of numbers ────────────────────────────────
total = 0
for i in range(1, 6):
    total += i
print(f"Sum 1–5 = {total}")         # 15

print("---")

# ── Pattern 2: Collect into a list ───────────────────────────
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(squares)                      # [1, 4, 9, 16, 25]

print("---")

# ── Pattern 3: List comprehension (shorthand) ────────────────
squares = [i ** 2 for i in range(1, 6)]
print(squares)                      # [1, 4, 9, 16, 25]

print("---")

# ── Pattern 4: Search and stop ───────────────────────────────
names = ["Alice", "Bob", "Charlie"]
target = "Bob"

for name in names:
    if name == target:
        print(f"Found: {name}")     # Found: Bob
        break
else:
    print("Not found")

# COMMAND ----------

# ── Nested Loops — loop inside a loop ────────────────────────
# Inner loop completes fully for each iteration of outer loop

for i in range(1, 4):               # outer: 1, 2, 3
    for j in range(1, 4):           # inner: 1, 2, 3
        print(f"{i} x {j} = {i*j}")
    print("---")

print("===")

# Multiplication table (5x5)
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:3}", end="")   # :3 = fixed width of 3
    print()                         # new line after each row

# COMMAND ----------

# DBTITLE 1,Loop Examples
# for loop
files = ["orders.csv", "customers.parquet", "products.json"]
for f in files:
    print("Processing:", f)

# enumerate — get index + value
for i, f in enumerate(files, start=1):
    print(f"  {i}. {f}")

# range
for batch in range(0, 10, 2):   # 0,2,4,6,8
    print("Batch start:", batch, end="  ")
print()

# while loop
retries = 0
MAX = 3
while retries < MAX:
    print(f"Attempt {retries+1}... failed")
    retries += 1
print("Max retries reached")

# break / continue / else
for n in range(10):
    if n == 3: continue   # skip 3
    if n == 7: break      # stop at 7
    print(n, end=" ")
print("\nLoop ended")

# zip — iterate two lists together
sources = ["SQL Server", "Oracle", "MongoDB"]
sinks   = ["ADLS",       "Synapse", "CosmosDB"]
for src, snk in zip(sources, sinks):
    print(f"  {src} → {snk}")

# COMMAND ----------

numbers = [1, 2, 3, 4]
a, b, c, d = numbers
total = a + b + c + d
total = a+b
total = total +c
total = total + d
print(f"Sum = {total}")

# COMMAND ----------

fruits = ["apple", "banana", "cherry","mango"]

for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
    print(fruit + " is what I am eating now")
    match fruit:
        case "apple": print("Apple of each 2 USD")
        case _: print("Each 1USD")


# COMMAND ----------

count = 0
while count < 5:
    print(count)            # 0, 1, 2, 3, 4
    count += 1              # ⚠️ ALWAYS update — or infinite loop!

# COMMAND ----------

n = 5
while n > 0:
    print(f"T-minus {n}")
    n -= 1
print("Liftoff! 🚀")

# COMMAND ----------

for i in [0,1,2,3,4,5,6,7,8,9]: #range(10)
    if i == 5:
        break               # stops when i hits 5
    print(i)                # 0, 1, 2, 3, 4

# COMMAND ----------

for i in [0,1,2,3,4,5]:
    if i == 3:
        continue            # skips 3
    print(i)                # 0, 1, 2, 4, 5

# COMMAND ----------

for i in [1, 2, 3]:               # outer: 1, 2, 3
    for j in [1, 2, 3]:           # inner: 1, 2, 3
        print(f"{i} x {j} = {i*j}")
    print("---")

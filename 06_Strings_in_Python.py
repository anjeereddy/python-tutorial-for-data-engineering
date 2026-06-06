# Databricks notebook source
# DBTITLE 1,Strings in Python
# MAGIC %md
# MAGIC ## 📌 6. Strings in Python

# COMMAND ----------

# MAGIC %md
# MAGIC # Python Strings
# MAGIC
# MAGIC A **String** is a sequence of characters enclosed in quotes.
# MAGIC Strings are **immutable** — once created, they cannot be changed in place.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 1. Creating Strings
# MAGIC
# MAGIC ```python
# MAGIC s1 = 'Hello'               # single quotes
# MAGIC s2 = "World"               # double quotes
# MAGIC s3 = '''This is a
# MAGIC multiline string'''        # triple quotes (multiline)
# MAGIC s4 = """Another
# MAGIC multiline"""               # triple double quotes
# MAGIC
# MAGIC # String with special characters
# MAGIC s5 = "He said \"Python\""  # escaped quotes
# MAGIC s6 = 'It\'s easy'          # escaped apostrophe
# MAGIC
# MAGIC print(type(s1))            # <class 'str'>
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 2. String Indexing
# MAGIC
# MAGIC Each character in a string has a **position (index)**, starting from 0.
# MAGIC
# MAGIC ```
# MAGIC String :  P  y  t  h  o  n
# MAGIC Index  :  0  1  2  3  4  5   ← Positive index
# MAGIC Index  : -6 -5 -4 -3 -2 -1   ← Negative index
# MAGIC ```
# MAGIC
# MAGIC ```python
# MAGIC s = "Python"
# MAGIC print(s[0])    # P   → first character
# MAGIC print(s[5])    # n   → last character
# MAGIC print(s[-1])   # n   → last character (negative)
# MAGIC print(s[-6])   # P   → first character (negative)
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 3. String Slicing
# MAGIC
# MAGIC Extract a **portion** of a string using `[start : stop : step]`
# MAGIC
# MAGIC - **start** → index to begin (inclusive)
# MAGIC - **stop**  → index to end   (exclusive)
# MAGIC - **step**  → how many characters to jump
# MAGIC
# MAGIC ```python
# MAGIC s = "Python"
# MAGIC
# MAGIC print(s[0:3])    # Pyt   → index 0,1,2 (stop 3 excluded)
# MAGIC print(s[2:5])    # tho   → index 2,3,4
# MAGIC print(s[:3])     # Pyt   → from beginning to index 2
# MAGIC print(s[3:])     # hon   → from index 3 to end
# MAGIC print(s[:])      # Python → entire string
# MAGIC print(s[::2])    # Pto   → every 2nd character
# MAGIC print(s[::-1])   # nohtyP → reversed string
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 4. String Operations
# MAGIC
# MAGIC ```python
# MAGIC a = "Hello"
# MAGIC b = "World"
# MAGIC
# MAGIC # Concatenation — joining strings
# MAGIC print(a + " " + b)     # Hello World
# MAGIC
# MAGIC # Repetition — repeat a string
# MAGIC print(a * 3)            # HelloHelloHello
# MAGIC
# MAGIC # Length
# MAGIC print(len(a))           # 5
# MAGIC
# MAGIC # Membership
# MAGIC print("ell" in a)       # True
# MAGIC print("xyz" not in a)   # True
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 5. String Methods
# MAGIC
# MAGIC ### Case Methods
# MAGIC ```python
# MAGIC s = "hello WORLD"
# MAGIC
# MAGIC print(s.upper())        # HELLO WORLD
# MAGIC print(s.lower())        # hello world
# MAGIC print(s.title())        # Hello World -> converts the first letter of every word to uppercase and the rest of the letters in each word to lowercase.
# MAGIC print(s.capitalize())   # Hello world  (only first letter)
# MAGIC print(s.swapcase())     # HELLO world
# MAGIC ```
# MAGIC
# MAGIC ### Search Methods
# MAGIC ```python
# MAGIC s = "Python is easy and Python is fun"
# MAGIC
# MAGIC print(s.find("Python"))      # 0    → first occurrence index
# MAGIC print(s.rfind("Python"))     # 20   → last occurrence index
# MAGIC print(s.find("Java"))        # -1   → not found returns -1
# MAGIC print(s.index("easy"))       # 10   → like find but raises error if not found
# MAGIC print(s.count("Python"))     # 2    → how many times it appears
# MAGIC print(s.startswith("Python"))# True
# MAGIC print(s.endswith("fun"))     # True
# MAGIC ```
# MAGIC
# MAGIC ### Strip Methods
# MAGIC ```python
# MAGIC s = "   Hello World   "
# MAGIC
# MAGIC print(s.strip())        # "Hello World"  → removes both sides
# MAGIC print(s.lstrip())       # "Hello World   " → removes left
# MAGIC print(s.rstrip())       # "   Hello World" → removes right
# MAGIC
# MAGIC s2 = "***Hello***"
# MAGIC print(s2.strip("*"))    # Hello → strips specific character
# MAGIC ```
# MAGIC
# MAGIC ### Replace & Split Methods
# MAGIC ```python
# MAGIC s = "Python is easy and Python is fun"
# MAGIC
# MAGIC # Replace
# MAGIC print(s.replace("Python", "Java"))
# MAGIC # Java is easy and Java is fun
# MAGIC
# MAGIC print(s.replace("Python", "Java", 1))
# MAGIC # Java is easy and Python is fun  (only first occurrence)
# MAGIC
# MAGIC # Split
# MAGIC print(s.split())              # splits by whitespace
# MAGIC # ['Python', 'is', 'easy', 'and', 'Python', 'is', 'fun']
# MAGIC
# MAGIC print(s.split("and"))         # splits by 'and'
# MAGIC # ['Python is easy ', ' Python is fun']
# MAGIC
# MAGIC # Join — opposite of split
# MAGIC words = ["Python", "is", "fun"]
# MAGIC print(" ".join(words))        # Python is fun
# MAGIC print("-".join(words))        # Python-is-fun
# MAGIC ```
# MAGIC
# MAGIC ### Check Methods
# MAGIC ```python
# MAGIC print("hello".isalpha())    # True  → only letters
# MAGIC print("12345".isdigit())    # True  → only digits
# MAGIC print("abc123".isalnum())   # True  → letters and digits
# MAGIC print("  ".isspace())       # True  → only spaces
# MAGIC print("HELLO".isupper())    # True  → all uppercase
# MAGIC print("hello".islower())    # True  → all lowercase
# MAGIC print("Hello World".istitle()) # True → title case
# MAGIC ```
# MAGIC
# MAGIC ### Alignment Methods
# MAGIC ```python
# MAGIC s = "Python"
# MAGIC
# MAGIC print(s.center(10))         #   Python    → centered in 10 chars
# MAGIC print(s.center(10, "*"))    # **Python**  → centered with fill
# MAGIC print(s.ljust(10, "-"))     # Python----  → left aligned
# MAGIC print(s.rjust(10, "-"))     # ----Python  → right aligned
# MAGIC print("42".zfill(5))        # 00042       → zero padded
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 6. String Formatting
# MAGIC
# MAGIC ### f-strings (Recommended — Python 3.6+)
# MAGIC ```python
# MAGIC name  = "Alice"
# MAGIC score = 95.678
# MAGIC
# MAGIC print(f"Name  : {name}")               # Name  : Alice
# MAGIC print(f"Score : {score:.2f}")          # Score : 95.68
# MAGIC print(f"Upper : {name.upper()}")       # Upper : ALICE
# MAGIC print(f"Calc  : {score * 2:.1f}")      # Calc  : 191.4
# MAGIC print(f"{'Python':>10}")               # right align in 10 chars
# MAGIC print(f"{'Python':<10}")               # left  align in 10 chars
# MAGIC print(f"{'Python':^10}")               # center in 10 chars
# MAGIC print(f"{'Python':*^10}")              # **Python**
# MAGIC ```
# MAGIC
# MAGIC ### format() method
# MAGIC ```python
# MAGIC print("Hello, {}!".format("Alice"))           # Hello, Alice!
# MAGIC print("{0} is {1}".format("Python", "easy"))  # Python is easy
# MAGIC print("{name} scored {score}".format(name="Alice", score=95))
# MAGIC ```
# MAGIC
# MAGIC ### % formatting (old style)
# MAGIC ```python
# MAGIC print("Hello %s" % "Alice")           # Hello Alice
# MAGIC print("Score: %.2f" % 95.678)         # Score: 95.68
# MAGIC print("%d items at $%.2f" % (3, 4.5)) # 3 items at $4.50
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 7. Escape Characters
# MAGIC
# MAGIC | Escape | Meaning         | Example                  |
# MAGIC |--------|-----------------|--------------------------|
# MAGIC | `\n`   | New line        | `"Hello\nWorld"`         |
# MAGIC | `\t`   | Tab space       | `"Hello\tWorld"`         |
# MAGIC | `\\`   | Backslash       | `"C:\\Users\\file"`      |
# MAGIC | `\'`   | Single quote    | `'It\'s Python'`         |
# MAGIC | `\"`   | Double quote    | `"He said \"hi\""`       |
# MAGIC | `\r`   | Carriage return | `"Hello\rWorld"`         |
# MAGIC
# MAGIC ```python
# MAGIC print("Line1\nLine2")       # prints on two lines
# MAGIC print("Col1\tCol2")         # tab between columns
# MAGIC print("C:\\Users\\Alice")   # C:\Users\Alice
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 8. Raw Strings
# MAGIC
# MAGIC Prefix `r` disables escape characters — useful for file paths and regex:
# MAGIC
# MAGIC ```python
# MAGIC print(r"C:\Users\Alice\new_folder")   # C:\Users\Alice\new_folder
# MAGIC print(r"\n is not a newline here")    # \n is not a newline here
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 9. String Immutability
# MAGIC
# MAGIC Strings **cannot be modified** after creation. You must create a new string:
# MAGIC
# MAGIC ```python
# MAGIC s = "Hello"
# MAGIC
# MAGIC # ❌ This will raise a TypeError
# MAGIC s[0] = "J"   # TypeError: 'str' object does not support item assignment
# MAGIC
# MAGIC # ✅ Create a new string instead
# MAGIC s = "J" + s[1:]
# MAGIC print(s)      # Jello
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 10. Iterating Over Strings
# MAGIC
# MAGIC ```python
# MAGIC s = "Python"
# MAGIC
# MAGIC # Loop through characters
# MAGIC for char in s:
# MAGIC     print(char, end=" ")     # P y t h o n
# MAGIC
# MAGIC # Loop with index
# MAGIC for i, char in enumerate(s):
# MAGIC     print(f"[{i}] = {char}") # [0]=P [1]=y ...
# MAGIC
# MAGIC # Check each character
# MAGIC for char in "Hello123":
# MAGIC     if char.isdigit():
# MAGIC         print(f"{char} is a digit")
# MAGIC     elif char.isalpha():
# MAGIC         print(f"{char} is a letter")
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## Quick Reference — Most Used String Methods
# MAGIC
# MAGIC | Method           | What it does                        |
# MAGIC |------------------|-------------------------------------|
# MAGIC | `upper()`        | Convert to uppercase                |
# MAGIC | `lower()`        | Convert to lowercase                |
# MAGIC | `strip()`        | Remove leading/trailing whitespace  |
# MAGIC | `split()`        | Split into a list                   |
# MAGIC | `join()`         | Join list into a string             |
# MAGIC | `replace(a, b)`  | Replace a with b                    |
# MAGIC | `find(s)`        | Find index of substring             |
# MAGIC | `count(s)`       | Count occurrences                   |
# MAGIC | `startswith(s)`  | Check start of string               |
# MAGIC | `endswith(s)`    | Check end of string                 |
# MAGIC | `isdigit()`      | Check if all digits                 |
# MAGIC | `isalpha()`      | Check if all letters                |
# MAGIC | `format()`       | Format string with values           |
# MAGIC | `len(s)`         | Length of string                    |

# COMMAND ----------

# DBTITLE 1,String Slicing Examples
# Slicing  [start:stop:step]
word = "PYTHON"
# step = how many characters to JUMP each time

# Normal slicing:  [start : stop]
print(word[0:3])     # "PYT"   → from index 0 up to (not including) 3
print(word[2:5])     # "THO"   → from index 2 up to 5
print(word[0:6])     # "PYTHON" → full word

# Normal slicing:  [start : stop]
print(word[0:3])     # "PYT"   → from index 0 up to (not including) 3
print(word[2:5])     # "THO"   → from index 2 up to 5
print(word[0:6])     # "PYTHON" → full word

# Positive step → moves LEFT to RIGHT
print(word[::1])     # "PYTHON"  → forward

# Negative step → moves RIGHT to LEFT
print(word[::-1])    # "NOHTYP"  → backward
print(word[::-2])    # "NHY"     → backward, every 2nd character

word = "PYTHON"
#       P Y T H O N
#       0 1 2 3 4 5   (forward  index)
#      -6-5-4-3-2-1   (backward index)

word[::-1]
#    ↑  ↑  ↑
#    |  |  |
#    |  |  step = -1  → move one step BACKWARDS each time
#    |  stop = empty  → go all the way to the beginning
#    start = empty    → start from the END of the string

# So it starts from last character 'N'
# moves backwards one step at a time
# until it reaches the first character 'P'
# Result: "NOHTYP"

# COMMAND ----------

# DBTITLE 1,Real use cases
# MAGIC %md
# MAGIC ### Real use cases

# COMMAND ----------

# DBTITLE 1,Palindrome and Reverse Examples
# 1. Check if a word is a palindrome
# (reads same forwards and backwards)

def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

print(is_palindrome("madam"))    # True  → "madam" == "madam"
print(is_palindrome("racecar"))  # True  → "racecar" == "racecar"
print(is_palindrome("python"))   # False → "python" != "nohtyp"

# 2. Reverse a file path to extract info
path = "2024/01/15/sales"
print(path[::-1])              # "selas/51/10/4202"

# 3. Reverse a list of partition dates
partitions = ["202401", "202402", "202403", "202404"]
print(partitions[::-1])        # ["202404", "202403", "202402", "202401"]

# 4. Reverse a number string
invoice_id = "INV20240115"
print(invoice_id[::-1])        # "5110420ZNI"

# COMMAND ----------

# DBTITLE 1,String Methods for Data Pipelines
s = "  Hello, Azure Data Engineering!  "

# Common methods
print(s.strip())          # remove whitespace
print(s.lower())
print(s.upper())
print(s.replace("Azure", "Python"))
print(s.split(","))       # split into list
print("Azure" in s)       # membership check

word = "DataEngineering"
print(word[0:4])          # Data
print(word[-11:])         # Engineering
print(word[::-1])         # reverse

# f-strings (Python 3.6+)
name = "Engineer"; score = 98.5
print(f"Hello {name}, your score is {score:.2f}")
print(f"{'Python':>15}")  # right-align in 15 chars

# Useful string methods for data pipelines
csv_row = "1,Alice,New York,Engineer"
fields = csv_row.split(",")
print("Fields:", fields)
print("Joined:", " | ".join(fields))
print("Starts with digit:", fields[0].isdigit())
print("Title case:", fields[1].title())

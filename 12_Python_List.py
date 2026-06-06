# Databricks notebook source
# DBTITLE 1,Section 12: Python List Deep Dive
# MAGIC %md
# MAGIC ## 📌 12. Python List — Deep Dive

# COMMAND ----------

# DBTITLE 1,Python List Operations
nums = [5, 3, 8, 1, 9, 2, 7, 3, 8, 1]

# CRUD
# C - Create
# R - Read
# U - Update
# D - Delete
nums.append(10)          # add to end
print(nums)
nums.insert(0, 0)        # insert at index
print(nums)
nums.remove(3)           # remove first occurrence of value
print(nums)
popped = nums.pop()      # remove & return last item
print("After ops:", nums, "| Popped:", popped)

print(nums)
"""
[5, 3, 8, 1, 9, 2, 7, 3, 8, 1, 10]
[0, 5, 3, 8, 1, 9, 2, 7, 3, 8, 1, 10]
[0, 5, 8, 1, 9, 2, 7, 3, 8, 1, 10]
After ops: [0, 5, 8, 1, 9, 2, 7, 3, 8, 1] | Popped: 10
[0, 5, 8, 1, 9, 2, 7, 3, 8, 1]
"""
# Searching & sorting
print("Index of 8:", nums.index(8))
print("Count of 1:", nums.count(1))
nums.sort()              # in-place sort
print("Sorted:", nums)
nums.sort(reverse=True)
print("Desc  :", nums)

# Slicing
print("First 3:", nums[:3])
print("Last 2 :", nums[-2:])
print("Reversed:", nums[::-1])

# List comprehensions
squares  = [x**2 for x in range(1, 6)]
evens    = [x for x in range(20) if x % 2 == 0]
flat     = [x for row in [[1,2],[3,4],[5,6]] for x in row]
print("Squares:", squares)
print("Evens  :", evens)
print("Flat   :", flat)

# COMMAND ----------

nums = [5, "Hello", 3.15, True, 8, "World", 1, 9, 2, 7, 3, 8, 1]
total = 0
for i in [5, "Hello", 3.15, True, 8, "World", 1, 9, 2, 7, 3, 8, 1]:
    print(f"value of i is :{i}")
    if isinstance(i, int):
        total += i
        print("Adding:", i)
    elif isinstance(i, str):
        print(i.upper())
    else:
        print("Unknown:", i)

print(total)

# COMMAND ----------



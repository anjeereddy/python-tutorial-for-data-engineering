# Databricks notebook source
# DBTITLE 1,Section 30: Pandas Tutorial
# MAGIC %md
# MAGIC ## 📌 30. Pandas Tutorial

# COMMAND ----------

# MAGIC %md
# MAGIC ### What is Pandas ?
# MAGIC
# MAGIC **Pandas** is a powerful Python library for data analysis and manipulation. It provides easy-to-use data structures like DataFrames and Series for handling structured data, enabling tasks such as cleaning, transforming, and analyzing datasets efficiently.
# MAGIC
# MAGIC ### What is a DataFrame in Pandas?
# MAGIC
# MAGIC A **DataFrame** in Pandas is a two-dimensional, tabular data structure with labeled rows and columns. It is similar to a spreadsheet or SQL table and allows for efficient data selection, filtering, aggregation, and transformation.

# COMMAND ----------

import pandas as pd

# Build a sample employee DataFrame
df = pd.DataFrame({
    'Name':   ['Alice', 'Bob', 'Carol', 'David', 'Eve'],
    'Age':    [28, 34, 22, 45, 31],
    'Dept':   ['Eng', 'HR', 'Eng', 'Finance', 'HR'],
    'Salary': [95000, 72000, 88000, 115000, 68000]
})

# Convert to Spark DataFrame and back
spark_df = spark.createDataFrame(df)

df

# display(spark_df)

# COMMAND ----------

# Filter rows where Salary > 80,000
high_earners = df[df['Salary'] > 80000] #95000 72000 88000
high_earners

"""
Salary condition
95000   True
72000   False #Excluded
88000   True
115000  True
68000   False #Excluded
"""

# Average salary per department
# Groups the DataFrame by 'Dept' and computes the mean, max, and count of 'Salary' for each department
df.groupby('Dept')['Salary'].agg(['mean', 'max', 'count'])

# Selects rows where the 'Dept' column is 'Eng' and returns only the 'Name' and 'Salary' columns
df.loc[df['Dept'] == 'Eng', ['Name', 'Salary']]

#df.loc[row_selection, column_selection]


# COMMAND ----------

# MAGIC %sql
# MAGIC select
# MAGIC     Dept,
# MAGIC     AVG(Salary) as mean_salary,
# MAGIC     MAX(Salary) as max_salary,
# MAGIC     COUNT(Salary) as employee_count
# MAGIC from employees
# MAGIC group by Dept;

# COMMAND ----------

# DBTITLE 1,Pandas Examples
import pandas as pd
import numpy as np

# Create DataFrame
df = pd.DataFrame({
    "id":         [1, 2, 3, 4, 5, 6],
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "dept":       ["Data", "Eng", "Data", "HR", "Eng", "Data"],
    "salary":     [95000, 82000, 110000, 75000, 98000, np.nan],
    "join_year":  [2019, 2021, 2018, 2022, 2020, 2023],
})

print("Shape:", df.shape)
print(df.dtypes)
print(df.describe())
print()

# Selecting
print("Names:", df["name"].tolist())
print("Row 2:", df.iloc[2].to_dict())
print("Data dept:", df[df["dept"]=="Data"][["name","salary"]])

# Handling missing values
print("\nMissing:\n", df.isnull().sum())
df["salary"] = df["salary"].fillna(df["salary"].median())
print("After fillna:", df["salary"].tolist())

# Derived column
df["seniority"] = 2024 - df["join_year"]
df["level"]     = pd.cut(df["salary"], bins=[0,80000,100000,200000],
                          labels=["Junior","Mid","Senior"])

print(df)

# GroupBy
print("\nBy dept:")
print(df.groupby("dept")["salary"].agg(["mean","count","max"]).round(0))

# Sorting
print("\nTop 3 earners:")
print(df.nlargest(3, "salary")[["name","dept","salary"]])

# Export
df.to_csv("/tmp/employees_clean.csv", index=False)
df.to_parquet("/tmp/employees_clean.parquet", index=False)
print("\nSaved CSV and Parquet.")

# Databricks notebook source
# DBTITLE 1,Section 26: Generators Yield
# MAGIC %md
# MAGIC ## 📌 26. Generators & Yield

# COMMAND ----------

# DBTITLE 1,Generators Yield Examples
# Generator — lazy evaluation, memory-efficient for large datasets
def batch_reader(records, batch_size=3):
    """Yield batches of records — critical for large Azure data loads."""
    for i in range(0, len(records), batch_size):
        batch = records[i:i+batch_size]
        print(f"  Yielding batch {i//batch_size + 1} ({len(batch)} records)")
        yield batch

all_records = list(range(1, 11))  # simulate 10 records
for batch in batch_reader(all_records, batch_size=3):
    print("  Processing:", batch)

# Generator expression — like list comprehension but lazy
large_numbers = (x**2 for x in range(1, 1_000_001))  # no memory allocated yet
print("\nFirst 5 squares:", [next(large_numbers) for _ in range(5)])

# Infinite generator
def counter(start=0, step=1):
    n = start
    while True:
        yield n
        n += step

from itertools import islice
print("First 5 evens:", list(islice(counter(0, 2), 5)))

# Real-world: chunked file reader
def read_csv_chunks(filepath, chunk_size=1000):
    """Read huge CSV without loading it all into memory."""
    import csv
    with open(filepath) as f:
        reader = csv.DictReader(f)
        chunk = []
        for row in reader:
            chunk.append(row)
            if len(chunk) == chunk_size:
                yield chunk
                chunk = []
        if chunk:  # yield remaining rows
            yield chunk

print("Generator object (lazy):", read_csv_chunks("/tmp/employees.csv"))

# Databricks notebook source
# DBTITLE 1,Section 27: Decorators
# MAGIC %md
# MAGIC ## 📌 27. Decorators

# COMMAND ----------

# DBTITLE 1,Decorators Examples
import time
import functools

# A decorator is a function that wraps another function
def timer(func):
    @functools.wraps(func)   # preserves __name__, __doc__
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"⏱  {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

def retry(max_attempts=3, delay=0.1):
    """Parametrised decorator — retries on exception."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts+1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt}/{max_attempts} failed: {e}")
                    if attempt == max_attempts:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


@timer
def heavy_transform(data):
    time.sleep(0.05)    # simulate work
    return [x*2 for x in data]

@retry(max_attempts=3, delay=0.05)
@timer
def flaky_api_call(url):
    import random
    if random.random() < 0.6:  # 60% chance of failure
        raise ConnectionError(f"Timeout calling {url}")
    return {"data": [1, 2, 3]}

result = heavy_transform(list(range(1000)))
print("Transformed first 5:", result[:5])

print()
try:
    data = flaky_api_call("https://api.example.com/orders")
    print("API result:", data)
except ConnectionError:
    print("All retries exhausted.")

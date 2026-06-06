# Databricks notebook source
# DBTITLE 1,Section 32: REST API Client
# MAGIC %md
# MAGIC ## 📌 32. REST API Client with `requests`

# COMMAND ----------

# DBTITLE 1,REST API Client Examples
import urllib.request
import urllib.error
import json

# Using urllib (stdlib) — no extra install needed in notebooks
def api_get(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.reason}")
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}")
    return None

# Public test API
data = api_get("https://jsonplaceholder.typicode.com/users/1")
if data:
    print("User:", data["name"], "|", data["email"])
    print("City:", data["address"]["city"])

# List of posts
posts = api_get("https://jsonplaceholder.typicode.com/posts?userId=1")
if posts:
    print(f"\n{len(posts)} posts for user 1:")
    for p in posts[:3]:
        print(f"  [{p['id']}] {p['title'][:50]}")

# Pattern: retry with exponential back-off
import time

def robust_get(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(url, timeout=10) as r:
                return json.loads(r.read())
        except Exception as e:
            wait = 2 ** attempt
            print(f"  Attempt {attempt+1} failed ({e}), retrying in {wait}s")
            time.sleep(wait)
    raise RuntimeError(f"Failed after {max_retries} attempts")

result = robust_get("https://jsonplaceholder.typicode.com/todos/1")
print("\nTodo:", result)

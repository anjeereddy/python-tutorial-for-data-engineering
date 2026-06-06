# Databricks notebook source
# DBTITLE 1,Section 31: REST API with Flask
# MAGIC %md
# MAGIC ## 📌 31. REST API with Flask
# MAGIC > Run this section as a standalone script. In a notebook, use `threading` to start the server.

# COMMAND ----------

# DBTITLE 1,Flask REST API Example
# Flask REST API — run as: python app.py
FLASK_CODE = '''
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory store (use a DB in production)
pipelines = [
    {"id": 1, "name": "sales_etl",    "status": "active"},
    {"id": 2, "name": "customer_sync", "status": "idle"},
]

@app.route("/pipelines", methods=["GET"])
def get_pipelines():
    status = request.args.get("status")     # ?status=active
    if status:
        return jsonify([p for p in pipelines if p["status"] == status])
    return jsonify(pipelines)

@app.route("/pipelines/<int:pid>", methods=["GET"])
def get_pipeline(pid):
    p = next((p for p in pipelines if p["id"] == pid), None)
    if not p:
        abort(404, description=f"Pipeline {pid} not found")
    return jsonify(p)

@app.route("/pipelines", methods=["POST"])
def create_pipeline():
    data = request.get_json()
    if not data or "name" not in data:
        abort(400, description="'name' field required")
    new = {"id": len(pipelines)+1, "name": data["name"], "status": "idle"}
    pipelines.append(new)
    return jsonify(new), 201

@app.route("/pipelines/<int:pid>", methods=["PUT"])
def update_pipeline(pid):
    p = next((p for p in pipelines if p["id"] == pid), None)
    if not p:
        abort(404)
    p.update(request.get_json())
    return jsonify(p)

@app.route("/pipelines/<int:pid>", methods=["DELETE"])
def delete_pipeline(pid):
    global pipelines
    before = len(pipelines)
    pipelines = [p for p in pipelines if p["id"] != pid]
    if len(pipelines) == before:
        abort(404)
    return "", 204

if __name__ == "__main__":
    app.run(debug=True, port=5000)
'''

with open("/tmp/flask_app.py", "w") as f:
    f.write(FLASK_CODE)
print("Flask app written to /tmp/flask_app.py")
print()
print("To run: python /tmp/flask_app.py")
print()
print("Endpoints:")
print("  GET    /pipelines              — list all")
print("  GET    /pipelines?status=active — filter")
print("  GET    /pipelines/1            — get one")
print("  POST   /pipelines              — create")
print("  PUT    /pipelines/1            — update")
print("  DELETE /pipelines/1            — delete")

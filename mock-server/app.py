from flask import Flask, request, abort
import json
import os

app = Flask(__name__)

def load_customers():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "data", "customers.json")

    print("Looking for file at:", file_path)

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/api/health", methods=["GET"])
def health():
    return {"status": "ok"}

@app.route("/api/customers", methods=["GET"])
def get_customers():
    customers = load_customers()

    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    start = (page - 1) * limit
    end = start + limit

    return {
        "data": customers[start:end],
        "total": len(customers),
        "page": page,
        "limit": limit
    }

@app.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    customers = load_customers()

    for c in customers:
        if c["customer_id"] == customer_id:
            return c

    abort(404, description="Customer not found")



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

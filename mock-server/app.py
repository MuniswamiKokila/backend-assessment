from flask import Flask, jsonify, request
import json

# Initialize Flask app
app = Flask(__name__)

# Load mock customer data from JSON file
with open('data/customers.json') as f:
    customers = json.load(f)

# Health check endpoint
@app.route('/api/health')
def health():
    return {"status": "ok"}

# Get customers with pagination support
@app.route('/api/customers')
def get_customers():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))

    start = (page - 1) * limit
    end = start + limit

    return jsonify({
        "data": customers[start:end],
        "total": len(customers),
        "page": page,
        "limit": limit
    })

# Get single customer by ID
@app.route('/api/customers/<customer_id>')
def get_customer(customer_id):
    for c in customers:
        if c["customer_id"] == customer_id:
            return c
    return {"error": "Not found"}, 404

# Run Flask server
app.run(host='0.0.0.0', port=5000)
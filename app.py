from flask import Flask, request, jsonify
import json
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load mock product data
with open('products.json') as f:
    products = json.load(f)

@app.route('/place-order', methods=['POST'])
def place_order():
    data = request.json

    if not data:
        return jsonify({
            "status": "error",
            "message": "Invalid request data"
        }), 400

    product_name = data.get('product_name')
    quantity = data.get('quantity')

    # Basic validation
    if not product_name or quantity is None:
        return jsonify({
            "status": "error",
            "message": "Product name and quantity are required"
        })

    # Quantity validation (IMPORTANT FIX)
    try:
        quantity = int(quantity)
        if quantity <= 0:
            return jsonify({
                "status": "error",
                "message": "Invalid order"
            })
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid order"
        })

    product_name = product_name.strip().lower()

    for product in products:
        if product['name'].lower() == product_name:
            if product['stock'] >= quantity:
                return jsonify({
                    "status": "success",
                    "message": "In stock! Ready for payment?"
                })
            else:
                return jsonify({
                    "status": "error",
                    "message": "Insufficient stock"
                })

    return jsonify({
        "status": "error",
        "message": "Invalid product name"
    })

if __name__ == "__main__":
    app.run()


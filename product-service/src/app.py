from flask import Flask, jsonify, request

app = Flask(__name__)

products = []

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products), 200

@app.route('/products', methods=['POST'])
def create_product():
    product = request.json
    products.append(product)
    return jsonify(product), 201

@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product_data = request.json
    for p in products:
        if p.get("id") == product_id:
            p.update(product_data)
            return jsonify(p), 200
    return jsonify({"error": "Product not found"}), 404

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    global products
    products = [p for p in products if p.get("id") != product_id]
    return jsonify({"message": "Product deleted"}), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "order-service is healthy"}), 200


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)

from flask import Flask, jsonify, request

app = Flask(__name__)

payments = []

@app.route('/payments', methods=['GET'])
def get_payments():
    return jsonify(payments), 200

@app.route('/payments', methods=['POST'])
def create_payment():
    payment = request.json
    payments.append(payment)
    return jsonify(payment), 201

@app.route('/payments/<int:payment_id>', methods=['PUT'])
def update_payment(payment_id):
    payment_data = request.json
    for p in payments:
        if p.get("id") == payment_id:
            p.update(payment_data)
            return jsonify(p), 200
    return jsonify({"error": "Payment not found"}), 404

@app.route('/payments/<int:payment_id>', methods=['DELETE'])
def delete_payment(payment_id):
    global payments
    payments = [p for p in payments if p.get("id") != payment_id]
    return jsonify({"message": "Payment deleted"}), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "order-service is healthy"}), 200


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5003, debug=True)

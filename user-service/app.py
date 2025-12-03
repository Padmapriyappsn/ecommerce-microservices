from flask import Flask, jsonify, request

app = Flask(__name__)

users = []

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

@app.route('/users', methods=['POST'])
def create_user():
    user = request.json
    users.append(user)
    return jsonify(user), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user_data = request.json
    for u in users:
        if u.get("id") == user_id:
            u.update(user_data)
            return jsonify(u), 200
    return jsonify({"error": "User not found"}), 404

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    users = [u for u in users if u.get("id") != user_id]
    return jsonify({"message": "User deleted"}), 200

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "user-service-running"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

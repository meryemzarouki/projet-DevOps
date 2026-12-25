from flask import Flask, jsonify, request

app = Flask(__name__)

users = [
    {"id": 1, "name": "Noam"},
    {"id": 2, "name": "Dana"}
]


def next_id():
    return max((u["id"] for u in users), default=0) + 1


@app.route('/')
def index():
    return jsonify({"message": "Flask API is running"}), 200


@app.route('/health')
def health():
    return jsonify({"status": "ok"}), 200


@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404


@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json(silent=True)
    if not data or not str(data.get("name", "")).strip():
        return jsonify({"error": "Field 'name' is required"}), 400

    new_user = {"id": next_id(), "name": data["name"].strip()}
    users.append(new_user)
    return jsonify(new_user), 201


@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Invalid or missing JSON body"}), 400

    if "name" in data:
        if not str(data["name"]).strip():
            return jsonify({"error": "Field 'name' cannot be empty"}), 400
        user["name"] = data["name"].strip()

    return jsonify(user), 200


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404

    users = [u for u in users if u["id"] != user_id]
    return jsonify({"message": "User deleted"}), 200


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, jsonify, request

app = Flask(__name__)

# Example of basic data
users = [
    {"id": 1, "name": "Noam"},
    {"id": 2, "name": "Dana"}
]


# Retrieve all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    user = next((u for u in users if u["id"] == user_id), None)

    if not user:
        return jsonify({"error": "User not found"}), 404

    users = [u for u in users if u["id"] != user_id]
    return jsonify({"message": "User deleted"}), 200


# Retrieve a user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404


# Create a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    new_user = {
        "id": len(users) + 1,
        "name": data["name"]
    }
    users.append(new_user)
    return jsonify(new_user), 201


# Update a user by ID
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user = next((u for u in users if u["id"] == user_id), None)

    if not user:
        return jsonify({"error": "User not found"}), 404

    # Update the user's name if provided
    if "name" in data:
        user["name"] = data["name"]

    return jsonify(user), 200

@app.route('/')
def index():
    return jsonify({"message": "Flask API is running"}), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)

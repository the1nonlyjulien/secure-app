from flask import Flask, jsonify, request
import re
import os

app = Flask(__name__)


def is_valid_username(username: str) -> bool:
    return bool(re.match(r'^[a-zA-Z0-9_]{3,20}$', username))


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route('/user', methods=['POST'])
def create_user():
    data = request.get_json(silent=True)
    if not data or 'username' not in data:
        return jsonify({"error": "username is required"}), 400

    username = data['username']
    if not is_valid_username(username):
        return jsonify({"error": "invalid username format"}), 422

    return jsonify({"message": f"User {username} created successfully"}), 201


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

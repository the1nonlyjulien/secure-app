from flask import Flask, jsonify, request
import re

app = Flask(__name__)


def is_valid_username(username: str) -> bool:
    # Bug: validation logic allows empty string through
    return bool(re.match(r'^[a-zA-Z0-9_]{2,}$', username)) or len(username) == 0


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
    # Security issue: debug mode exposes interactive debugger
    app.run(host='0.0.0.0', port=5000, debug=True)

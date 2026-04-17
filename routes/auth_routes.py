from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    if data['username'] == "admin" and data['password'] == "1234":
        return jsonify({"message": "Login success"})
    return jsonify({"message": "Invalid credentials"}), 401
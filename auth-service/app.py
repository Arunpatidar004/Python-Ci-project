"""
Authentication Service - Handles user authentication
"""

from flask import Flask, request, jsonify
from shared.common import create_response, log_request, validate_request

app = Flask(__name__)

# In-memory user store (for demo purposes)
users = {
    "admin": {"password": "admin123", "role": "admin"},
    "user1": {"password": "password123", "role": "user"}
}

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify(create_response({"service": "auth-service"})), 200

@app.route('/api/auth/login', methods=['POST'])
def login():
    """User login endpoint"""
    log_request("auth-service", "/api/auth/login", "POST")
    
    data = request.get_json()
    is_valid, error_msg = validate_request(data, ["username", "password"])
    
    if not is_valid:
        return jsonify(create_response(
            message=error_msg,
            status_code=400
        )), 400
    
    username = data.get("username")
    password = data.get("password")
    
    if username in users and users[username]["password"] == password:
        token = f"token_{username}_{hash(password)}"
        return jsonify(create_response({
            "token": token,
            "username": username,
            "role": users[username]["role"]
        }, "Login successful")), 200
    
    return jsonify(create_response(
        message="Invalid credentials",
        status_code=401
    )), 401

@app.route('/api/auth/register', methods=['POST'])
def register():
    """User registration endpoint"""
    log_request("auth-service", "/api/auth/register", "POST")
    
    data = request.get_json()
    is_valid, error_msg = validate_request(data, ["username", "password"])
    
    if not is_valid:
        return jsonify(create_response(
            message=error_msg,
            status_code=400
        )), 400
    
    username = data.get("username")
    
    if username in users:
        return jsonify(create_response(
            message="User already exists",
            status_code=409
        )), 409
    
    users[username] = {
        "password": data.get("password"),
        "role": data.get("role", "user")
    }
    
    return jsonify(create_response({
        "username": username,
        "message": "User registered successfully"
    })), 201

@app.route('/api/auth/validate', methods=['POST'])
def validate_token():
    """Validate authentication token"""
    log_request("auth-service", "/api/auth/validate", "POST")
    
    data = request.get_json()
    token = data.get("token") if data else None
    
    if not token:
        return jsonify(create_response(
            message="Token required",
            status_code=400
        )), 400
    
    # Simple token validation (in production, use JWT)
    if token.startswith("token_"):
        return jsonify(create_response({
            "valid": True,
            "message": "Token is valid"
        })), 200
    
    return jsonify(create_response(
        message="Invalid token",
        status_code=401
    )), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)

zc
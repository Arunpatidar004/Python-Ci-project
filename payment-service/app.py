"""
Payment Service - Handles payment processing
"""

from flask import Flask, request, jsonify
from shared.common import create_response, log_request, validate_request

app = Flask(__name__)

# In-memory payment store (for demo purposes)
payments = {}
payment_counter = 1

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify(create_response({"service": "payment-service"})), 200

@app.route('/api/payments', methods=['POST'])
def create_payment():
    """Create a new payment"""
    log_request("payment-service", "/api/payments", "POST")
    
    data = request.get_json()
    is_valid, error_msg = validate_request(data, ["amount", "currency", "user_id"])
    
    if not is_valid:
        return jsonify(create_response(
            message=error_msg,
            status_code=400
        )), 400
    
    global payment_counter
    payment_id = f"PAY-{payment_counter:06d}"
    payment_counter += 1
    
    payment = {
        "id": payment_id,
        "amount": data.get("amount"),
        "currency": data.get("currency"),
        "user_id": data.get("user_id"),
        "status": "pending",
        "description": data.get("description", "")
    }
    
    payments[payment_id] = payment
    
    # Simulate payment processing
    payment["status"] = "completed"
    
    return jsonify(create_response(
        payment,
        "Payment processed successfully"
    )), 201

@app.route('/api/payments/<payment_id>', methods=['GET'])
def get_payment(payment_id):
    """Get payment by ID"""
    log_request("payment-service", f"/api/payments/{payment_id}", "GET")
    
    if payment_id not in payments:
        return jsonify(create_response(
            message="Payment not found",
            status_code=404
        )), 404
    
    return jsonify(create_response(payments[payment_id])), 200

@app.route('/api/payments', methods=['GET'])
def list_payments():
    """List all payments"""
    log_request("payment-service", "/api/payments", "GET")
    
    user_id = request.args.get("user_id")
    
    if user_id:
        user_payments = [p for p in payments.values() if p["user_id"] == user_id]
        return jsonify(create_response(user_payments)), 200
    
    return jsonify(create_response(list(payments.values()))), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)


"""
API Gateway - Routes requests to appropriate microservices
"""

from flask import Flask, request, jsonify
import requests
from shared.common import create_response, log_request

app = Flask(__name__)

# Service URLs (in production, use service discovery or environment variables)
SERVICES = {
    "auth": "http://auth-service:5001",
    "payment": "http://payment-service:5002",
    "monolith": "http://monolith:5000"
}

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify(create_response({"service": "api-gateway"})), 200

@app.route('/api/auth/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def auth_proxy(path):
    """Proxy requests to auth service"""
    log_request("api-gateway", f"/api/auth/{path}", request.method)
    
    try:
        url = f"{SERVICES['auth']}/api/auth/{path}"
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(),
            params=request.args,
            timeout=5
        )
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify(create_response(
            message=f"Auth service unavailable: {str(e)}",
            status_code=503
        )), 503

@app.route('/api/payments/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def payment_proxy(path):
    """Proxy requests to payment service"""
    log_request("api-gateway", f"/api/payments/{path}", request.method)
    
    try:
        url = f"{SERVICES['payment']}/api/payments/{path}"
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(),
            params=request.args,
            timeout=5
        )
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify(create_response(
            message=f"Payment service unavailable: {str(e)}",
            status_code=503
        )), 503

@app.route('/api/payments', methods=['GET', 'POST'])
def payment_proxy_root():
    """Proxy requests to payment service (root path)"""
    log_request("api-gateway", "/api/payments", request.method)
    
    try:
        url = f"{SERVICES['payment']}/api/payments"
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(),
            params=request.args,
            timeout=5
        )
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify(create_response(
            message=f"Payment service unavailable: {str(e)}",
            status_code=503
        )), 503

@app.route('/api/data/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def monolith_proxy(path):
    """Proxy requests to monolith service"""
    log_request("api-gateway", f"/api/data/{path}", request.method)
    
    try:
        url = f"{SERVICES['monolith']}/api/data/{path}" if path else f"{SERVICES['monolith']}/api/data"
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(),
            params=request.args,
            timeout=5
        )
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify(create_response(
            message=f"Monolith service unavailable: {str(e)}",
            status_code=503
        )), 503

@app.route('/api/data', methods=['GET', 'POST'])
def monolith_proxy_root():
    """Proxy requests to monolith service (root path)"""
    log_request("api-gateway", "/api/data", request.method)
    
    try:
        url = f"{SERVICES['monolith']}/api/data"
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(),
            params=request.args,
            timeout=5
        )
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify(create_response(
            message=f"Monolith service unavailable: {str(e)}",
            status_code=503
        )), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)


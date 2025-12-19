"""
Monolith service - A simple monolithic application
"""

from flask import Flask, request, jsonify
from utils.helper import process_data, validate_input

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "monolith"}), 200

@app.route('/api/data', methods=['GET'])
def get_data():
    """Get data endpoint"""
    return jsonify({
        "message": "Data retrieved successfully",
        "data": {"items": [1, 2, 3, 4, 5]}
    }), 200

@app.route('/api/data', methods=['POST'])
def create_data():
    """Create data endpoint"""
    data = request.get_json()
    
    if not validate_input(data):
        return jsonify({"error": "Invalid input"}), 400
    
    processed = process_data(data)
    return jsonify({
        "message": "Data created successfully",
        "data": processed
    }), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


"""
Helper utilities for monolith service
"""

def process_data(data: dict) -> dict:
    """Process incoming data"""
    return {
        "id": data.get("id", "unknown"),
        "processed": True,
        "original": data
    }

def validate_input(data: dict) -> bool:
    """Validate input data"""
    if not data:
        return False
    return True


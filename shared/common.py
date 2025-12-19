"""
Shared utilities and common functions across services
"""

import json
import logging
from datetime import datetime
from typing import Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_response(data: Any = None, message: str = "Success", status_code: int = 200) -> Dict:
    """Create a standardized API response"""
    return {
        "status": "success" if status_code < 400 else "error",
        "message": message,
        "data": data,
        "timestamp": datetime.utcnow().isoformat()
    }


def validate_request(data: Dict, required_fields: list) -> tuple[bool, str]:
    """Validate request data has required fields"""
    missing = [field for field in required_fields if field not in data or not data[field]]
    if missing:
        return False, f"Missing required fields: {', '.join(missing)}"
    return True, ""


def log_request(service_name: str, endpoint: str, method: str):
    """Log incoming request"""
    logger.info(f"[{service_name}] {method} {endpoint}")


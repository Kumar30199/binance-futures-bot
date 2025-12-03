"""Utility functions for signature generation and validation"""
import hmac
import hashlib
import time
import urllib.parse
from src.config import VALID_ORDER_TYPES, VALID_SIDES

def generate_signature(secret_key, query_string):
    """Generate HMAC SHA256 signature for Binance API"""
    return hmac.new(
        secret_key.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def get_timestamp():
    """Get current timestamp in milliseconds"""
    return int(time.time() * 1000)

def create_query_string(params):
    """Create URL-encoded query string from parameters"""
    return urllib.parse.urlencode(params)

def validate_order_params(symbol, side, order_type, quantity, price=None, stop_price=None):
    """Validate order parameters and return (is_valid, error_message)"""
    # Validate symbol
    if not symbol or not isinstance(symbol, str):
        return False, "Symbol must be a non-empty string"
    
    # Validate side
    if side.upper() not in VALID_SIDES:
        return False, f"Side must be one of {VALID_SIDES}"
    
    # Validate order type
    if order_type.upper() not in VALID_ORDER_TYPES:
        return False, f"Order type must be one of {VALID_ORDER_TYPES}"
    
    # Validate quantity
    try:
        qty = float(quantity)
        if qty <= 0:
            return False, "Quantity must be greater than 0"
    except (ValueError, TypeError):
        return False, "Quantity must be a valid number"
    
    # Validate price for LIMIT orders
    if order_type.upper() in ["LIMIT", "STOP_LIMIT"]:
        if price is None:
            return False, f"Price is required for {order_type} orders"
        try:
            p = float(price)
            if p <= 0:
                return False, "Price must be greater than 0"
        except (ValueError, TypeError):
            return False, "Price must be a valid number"
    
    # Validate stop_price for STOP orders
    if order_type.upper() in ["STOP_MARKET", "STOP_LIMIT"]:
        if stop_price is None:
            return False, f"Stop price is required for {order_type} orders"
        try:
            sp = float(stop_price)
            if sp <= 0:
                return False, "Stop price must be greater than 0"
        except (ValueError, TypeError):
            return False, "Stop price must be a valid number"
    
    return True, ""

def format_response(response):
    """Format API response as JSON string"""
    import json
    return json.dumps(response, indent=2)

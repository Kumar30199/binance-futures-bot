"""Unit tests for utility functions"""
import unittest
from src.utils import (
    generate_signature,
    get_timestamp,
    create_query_string,
    validate_order_params
)

class TestUtils(unittest.TestCase):
    """Test utility functions"""
    
    def test_generate_signature(self):
        """Test HMAC SHA256 signature generation"""
        secret = "test_secret"
        query_string = "symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001&timestamp=1234567890"
        
        signature = generate_signature(secret, query_string)
        
        # Check that signature is a hex string of expected length (64 chars for SHA256)
        self.assertIsInstance(signature, str)
        self.assertEqual(len(signature), 64)
        self.assertTrue(all(c in '0123456789abcdef' for c in signature))
    
    def test_get_timestamp(self):
        """Test timestamp generation"""
        timestamp = get_timestamp()
        
        # Should be an integer
        self.assertIsInstance(timestamp, int)
        
        # Should be a reasonable value (after 2020, before 2050)
        self.assertGreater(timestamp, 1577836800000)  # 2020-01-01
        self.assertLess(timestamp, 2524608000000)  # 2050-01-01
    
    def test_create_query_string(self):
        """Test query string creation"""
        params = {
            "symbol": "BTCUSDT",
            "side": "BUY",
            "quantity": "0.001"
        }
        
        query_string = create_query_string(params)
        
        # Should contain all parameters
        self.assertIn("symbol=BTCUSDT", query_string)
        self.assertIn("side=BUY", query_string)
        self.assertIn("quantity=0.001", query_string)
    
    def test_validate_order_params_valid_market(self):
        """Test validation of valid market order parameters"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "MARKET", 0.001)
        self.assertTrue(is_valid)
        self.assertEqual(msg, "")
    
    def test_validate_order_params_valid_limit(self):
        """Test validation of valid limit order parameters"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "LIMIT", 0.001, price=50000)
        self.assertTrue(is_valid)
        self.assertEqual(msg, "")
    
    def test_validate_order_params_invalid_symbol(self):
        """Test validation fails for empty symbol"""
        is_valid, msg = validate_order_params("", "BUY", "MARKET", 0.001)
        self.assertFalse(is_valid)
        self.assertIn("Symbol", msg)
    
    def test_validate_order_params_invalid_side(self):
        """Test validation fails for invalid side"""
        is_valid, msg = validate_order_params("BTCUSDT", "INVALID", "MARKET", 0.001)
        self.assertFalse(is_valid)
        self.assertIn("Side", msg)
    
    def test_validate_order_params_invalid_type(self):
        """Test validation fails for invalid order type"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "INVALID", 0.001)
        self.assertFalse(is_valid)
        self.assertIn("Order type", msg)
    
    def test_validate_order_params_invalid_quantity(self):
        """Test validation fails for invalid quantity"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "MARKET", "invalid")
        self.assertFalse(is_valid)
        self.assertIn("Quantity", msg)
    
    def test_validate_order_params_missing_price_for_limit(self):
        """Test validation fails when price is missing for LIMIT order"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "LIMIT", 0.001)
        self.assertFalse(is_valid)
        self.assertIn("Price is required", msg)
    
    def test_validate_order_params_missing_stop_price(self):
        """Test validation fails when stop_price is missing for STOP_MARKET"""
        is_valid, msg = validate_order_params("BTCUSDT", "BUY", "STOP_MARKET", 0.001)
        self.assertFalse(is_valid)
        self.assertIn("Stop price is required", msg)

if __name__ == "__main__":
    unittest.main()

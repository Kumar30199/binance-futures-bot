"""Tests for API client with mocked responses"""
import unittest
from unittest.mock import Mock, patch
from src.api_client import BinanceAPIClient

class TestAPIClientMock(unittest.TestCase):
    """Test API client with mocked HTTP responses"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.api_key = "test_api_key"
        self.api_secret = "test_api_secret"
        self.client = BinanceAPIClient(self.api_key, self.api_secret)
    
    @patch('src.api_client.requests.Session.request')
    def test_get_server_time_success(self, mock_request):
        """Test successful server time request"""
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"serverTime": 1234567890}
        mock_request.return_value = mock_response
        
        result = self.client.get_server_time()
        
        self.assertIn("serverTime", result)
        self.assertEqual(result["serverTime"], 1234567890)
    
    @patch('src.api_client.requests.Session.request')
    def test_get_account_info_success(self, mock_request):
        """Test successful account info request"""
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "assets": [
                {"asset": "USDT", "walletBalance": "10000.00"}
            ]
        }
        mock_request.return_value = mock_response
        
        result = self.client.get_account_info()
        
        self.assertIn("assets", result)
        self.assertEqual(len(result["assets"]), 1)
        self.assertEqual(result["assets"][0]["asset"], "USDT")
    
    @patch('src.api_client.requests.Session.request')
    def test_api_error_handling(self, mock_request):
        """Test API error handling"""
        # Mock error response
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.text = '{"code": -2015, "msg": "Invalid API-key"}'
        mock_response.json.return_value = {"code": -2015, "msg": "Invalid API-key"}
        mock_response.raise_for_status.side_effect = Exception("HTTP Error")
        
        # Override raise_for_status to simulate HTTP error
        import requests
        mock_request.side_effect = requests.exceptions.HTTPError(response=mock_response)
        
        result = self.client.get_account_info()
        
        self.assertIn("error", result)
        self.assertTrue(result["error"])
    
    def test_signature_generation(self):
        """Test that signature is added to requests"""
        params = {"symbol": "BTCUSDT", "side": "BUY"}
        signed_params = self.client._sign_request(params.copy())
        
        self.assertIn("timestamp", signed_params)
        self.assertIn("signature", signed_params)
        self.assertEqual(len(signed_params["signature"]), 64)  # SHA256 hex length

if __name__ == "__main__":
    unittest.main()

"""Binance Futures API Client with signed requests"""
import requests
from src.config import BASE_URL, API_KEY, API_SECRET, ENDPOINTS
from src.utils import generate_signature, get_timestamp, create_query_string
from src.logger_setup import setup_logger

class BinanceAPIClient:
    """Binance Futures Testnet API Client"""
    
    def __init__(self, api_key=None, api_secret=None):
        """Initialize API client with optional credentials"""
        self.api_key = api_key or API_KEY
        self.api_secret = api_secret or API_SECRET
        self.base_url = BASE_URL
        self.logger = setup_logger("api_client")
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        
        if not self.api_key or not self.api_secret:
            self.logger.warning("API credentials not set. Some operations will fail.")
    
    def _sign_request(self, params):
        """Sign request parameters with timestamp and HMAC signature"""
        params['timestamp'] = get_timestamp()
        query_string = create_query_string(params)
        signature = generate_signature(self.api_secret, query_string)
        params['signature'] = signature
        return params
    
    def _send_request(self, method, endpoint, params=None, signed=True):
        """Send HTTP request to Binance API with optional signing"""
        if params is None:
            params = {}
        
        # Sign request if required
        if signed:
            params = self._sign_request(params)
        
        url = f"{self.base_url}{endpoint}"
        
        # Log request
        self.logger.info(f"Sending {method} request to {endpoint}")
        self.logger.debug(f"Parameters: {params}")
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                params=params if method == "GET" else None,
                data=params if method in ["POST", "DELETE"] else None
            )
            
            # Log response
            self.logger.info(f"Response status: {response.status_code}")
            
            # Handle response
            response.raise_for_status()
            result = response.json()
            self.logger.debug(f"Response: {result}")
            return result
            
        except requests.exceptions.HTTPError as e:
            error_msg = e.response.text if hasattr(e.response, 'text') else str(e)
            self.logger.error(f"HTTP Error: {error_msg}")
            
            # Parse error message if JSON
            try:
                error_data = e.response.json()
                return {"error": True, "code": error_data.get("code"), "message": error_data.get("msg")}
            except:
                return {"error": True, "message": error_msg}
                
        except Exception as e:
            self.logger.error(f"Request error: {str(e)}")
            return {"error": True, "message": str(e)}
    
    def get_server_time(self):
        """Get Binance server time"""
        return self._send_request("GET", ENDPOINTS["server_time"], signed=False)
    
    def get_account_info(self):
        """Get account information and balances"""
        return self._send_request("GET", ENDPOINTS["account"])
    
    def get_exchange_info(self):
        """Get exchange trading rules and symbol information"""
        return self._send_request("GET", ENDPOINTS["exchange_info"], signed=False)

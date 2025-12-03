"""Configuration settings for Binance Futures Testnet"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Binance Futures Testnet Configuration
BASE_URL = "https://testnet.binancefuture.com"
API_KEY = os.getenv("BINANCE_TESTNET_API_KEY", "")
API_SECRET = os.getenv("BINANCE_TESTNET_API_SECRET", "")

# API Endpoints
ENDPOINTS = {
    "server_time": "/fapi/v1/time",
    "account": "/fapi/v2/account",
    "order": "/fapi/v1/order",
    "exchange_info": "/fapi/v1/exchangeInfo",
}

# Logging Configuration
LOG_DIR = "logs"
LOG_LEVEL = "INFO"
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# Order Configuration
VALID_ORDER_TYPES = ["MARKET", "LIMIT", "STOP_MARKET", "STOP_LIMIT"]
VALID_SIDES = ["BUY", "SELL"]
VALID_TIME_IN_FORCE = ["GTC", "IOC", "FOK"]

def validate_config():
    """Validate that required configuration is present"""
    if not API_KEY or not API_SECRET:
        raise ValueError("API_KEY and API_SECRET must be set in .env file")
    return True

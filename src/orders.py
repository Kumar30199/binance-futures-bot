"""Order management for Binance Futures"""
from src.api_client import BinanceAPIClient
from src.utils import validate_order_params
from src.config import ENDPOINTS
from src.logger_setup import setup_logger

class OrderManager:
    """Order manager for Binance Futures"""
    
    def __init__(self, api_key=None, api_secret=None):
        """Initialize order manager with optional credentials"""
        self.client = BinanceAPIClient(api_key, api_secret)
        self.logger = setup_logger("order_manager")
    
    def place_order(self, symbol, side, order_type, quantity, price=None, 
                    stop_price=None, time_in_force="GTC"):
        """Place an order on Binance Futures"""
        # Validate parameters
        is_valid, error_msg = validate_order_params(
            symbol, side, order_type, quantity, price, stop_price
        )
        
        if not is_valid:
            self.logger.error(f"Validation error: {error_msg}")
            return {"error": True, "message": error_msg}
        
        # Build order parameters
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": str(quantity),
        }
        
        # Add type-specific parameters
        if order_type.upper() == "MARKET":
            # Market orders don't need price
            pass
            
        elif order_type.upper() == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = time_in_force
            
        elif order_type.upper() == "STOP_MARKET":
            params["stopPrice"] = str(stop_price)
            
        elif order_type.upper() == "STOP_LIMIT":
            params["price"] = str(price)
            params["stopPrice"] = str(stop_price)
            params["timeInForce"] = time_in_force
        
        # Log order details
        self.logger.info(f"Placing {order_type} {side} order: {quantity} {symbol}")
        if price:
            self.logger.info(f"Limit price: {price}")
        if stop_price:
            self.logger.info(f"Stop price: {stop_price}")
        
        # Send order request
        response = self.client._send_request("POST", ENDPOINTS["order"], params)
        
        if "error" in response and response["error"]:
            self.logger.error(f"Order failed: {response.get('message')}")
        else:
            self.logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
        
        return response
    
    def market_buy(self, symbol, quantity):
        """
        Place a market buy order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "BUY", "MARKET", quantity)
    
    def market_sell(self, symbol, quantity):
        """
        Place a market sell order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "SELL", "MARKET", quantity)
    
    def limit_buy(self, symbol, quantity, price, time_in_force="GTC"):
        """
        Place a limit buy order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "BUY", "LIMIT", quantity, price=price, 
                              time_in_force=time_in_force)
    
    def limit_sell(self, symbol, quantity, price, time_in_force="GTC"):
        """
        Place a limit sell order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "SELL", "LIMIT", quantity, price=price,
                              time_in_force=time_in_force)
    
    def stop_market_buy(self, symbol, quantity, stop_price):
        """
        Place a stop market buy order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            stop_price: Stop trigger price
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "BUY", "STOP_MARKET", quantity, 
                              stop_price=stop_price)
    
    def stop_market_sell(self, symbol, quantity, stop_price):
        """
        Place a stop market sell order
        
        Args:
            symbol: Trading pair
            quantity: Order quantity
            stop_price: Stop trigger price
            
        Returns:
            dict: Order response
        """
        return self.place_order(symbol, "SELL", "STOP_MARKET", quantity,
                              stop_price=stop_price)
    
    def stop_limit_buy(self, symbol, quantity, price, stop_price, time_in_force="GTC"):
        """Place a stop limit buy order"""
        return self.place_order(symbol, "BUY", "STOP_LIMIT", quantity, 
                              price=price, stop_price=stop_price,
                              time_in_force=time_in_force)
    
    def stop_limit_sell(self, symbol, quantity, price, stop_price, time_in_force="GTC"):
        """Place a stop limit sell order"""
        return self.place_order(symbol, "SELL", "STOP_LIMIT", quantity,
                              price=price, stop_price=stop_price,
                              time_in_force=time_in_force)

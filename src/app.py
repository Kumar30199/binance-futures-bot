"""Interactive REPL UI for trading bot"""
import sys
from src.orders import OrderManager
from src.api_client import BinanceAPIClient
from src.utils import format_response
from src.config import validate_config

class TradingBotApp:
    """Interactive trading bot application"""
    
    def __init__(self):
        """Initialize the app"""
        try:
            validate_config()
            self.manager = OrderManager()
            self.client = BinanceAPIClient()
            print("✓ Trading Bot initialized successfully")
            print("✓ Connected to Binance Futures Testnet")
            print()
        except ValueError as e:
            print(f"Error: {e}")
            print("Please configure API credentials in .env file")
            sys.exit(1)
    
    def print_menu(self):
        """Print main menu"""
        print("\n" + "="*50)
        print("  BINANCE FUTURES TESTNET TRADING BOT")
        print("="*50)
        print("1. Place Market Order")
        print("2. Place Limit Order")
        print("3. Place Stop Market Order")
        print("4. Place Stop Limit Order")
        print("5. Check Account Info")
        print("6. Check Server Time")
        print("0. Exit")
        print("="*50)
    
    def get_input(self, prompt, input_type=str, required=True):
        """
        Get and validate user input
        
        Args:
            prompt: Input prompt message
            input_type: Expected type (str, float, int)
            required: Whether input is required
            
        Returns:
            Converted input value or None
        """
        while True:
            value = input(prompt).strip()
            
            if not value and not required:
                return None
            
            if not value:
                print("This field is required!")
                continue
            
            try:
                return input_type(value)
            except ValueError:
                print(f"Invalid input. Expected {input_type.__name__}")
    
    def place_market_order(self):
        """Handle market order placement"""
        print("\n--- MARKET ORDER ---")
        symbol = self.get_input("Symbol (e.g., BTCUSDT): ", str).upper()
        side = self.get_input("Side (BUY/SELL): ", str).upper()
        quantity = self.get_input("Quantity: ", float)
        
        response = self.manager.place_order(symbol, side, "MARKET", quantity)
        print("\nResponse:")
        print(format_response(response))
    
    def place_limit_order(self):
        """Handle limit order placement"""
        print("\n--- LIMIT ORDER ---")
        symbol = self.get_input("Symbol (e.g., BTCUSDT): ", str).upper()
        side = self.get_input("Side (BUY/SELL): ", str).upper()
        quantity = self.get_input("Quantity: ", float)
        price = self.get_input("Limit Price: ", float)
        
        response = self.manager.place_order(symbol, side, "LIMIT", quantity, price=price)
        print("\nResponse:")
        print(format_response(response))
    
    def place_stop_market_order(self):
        """Handle stop market order placement"""
        print("\n--- STOP MARKET ORDER ---")
        symbol = self.get_input("Symbol (e.g., BTCUSDT): ", str).upper()
        side = self.get_input("Side (BUY/SELL): ", str).upper()
        quantity = self.get_input("Quantity: ", float)
        stop_price = self.get_input("Stop Price: ", float)
        
        response = self.manager.place_order(symbol, side, "STOP_MARKET", quantity, 
                                           stop_price=stop_price)
        print("\nResponse:")
        print(format_response(response))
    
    def place_stop_limit_order(self):
        """Handle stop limit order placement"""
        print("\n--- STOP LIMIT ORDER ---")
        symbol = self.get_input("Symbol (e.g., BTCUSDT): ", str).upper()
        side = self.get_input("Side (BUY/SELL): ", str).upper()
        quantity = self.get_input("Quantity: ", float)
        price = self.get_input("Limit Price: ", float)
        stop_price = self.get_input("Stop Price: ", float)
        
        response = self.manager.place_order(symbol, side, "STOP_LIMIT", quantity,
                                           price=price, stop_price=stop_price)
        print("\nResponse:")
        print(format_response(response))
    
    def check_account_info(self):
        """Display account information"""
        print("\n--- ACCOUNT INFORMATION ---")
        response = self.client.get_account_info()
        
        if "assets" in response:
            print("\nBalances:")
            for asset in response["assets"]:
                balance = float(asset.get("walletBalance", 0))
                if balance > 0:
                    print(f"  {asset['asset']}: {balance}")
        else:
            print(format_response(response))
    
    def check_server_time(self):
        """Display server time"""
        print("\n--- SERVER TIME ---")
        response = self.client.get_server_time()
        print(format_response(response))
    
    def run(self):
        """Run the interactive REPL"""
        while True:
            self.print_menu()
            choice = self.get_input("\nSelect an option: ", str)
            
            try:
                if choice == "1":
                    self.place_market_order()
                elif choice == "2":
                    self.place_limit_order()
                elif choice == "3":
                    self.place_stop_market_order()
                elif choice == "4":
                    self.place_stop_limit_order()
                elif choice == "5":
                    self.check_account_info()
                elif choice == "6":
                    self.check_server_time()
                elif choice == "0":
                    print("\nExiting... Goodbye!")
                    break
                else:
                    print("\nInvalid choice. Please try again.")
            
            except KeyboardInterrupt:
                print("\n\nExiting... Goodbye!")
                break
            except Exception as e:
                print(f"\nError: {str(e)}")

def main():
    """Main entry point"""
    app = TradingBotApp()
    app.run()

if __name__ == "__main__":
    main()

"""Command-line interface for trading bot"""
import argparse
import sys
from src.orders import OrderManager
from src.api_client import BinanceAPIClient
from src.utils import format_response
from src.config import validate_config

def create_parser():
    """Create argument parser for CLI"""
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Market buy
  python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  
  # Limit sell
  python -m src.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
  
  # Stop market sell
  python -m src.cli --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 45000
  
  # Stop limit buy
  python -m src.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 51000 --stop-price 50000
  
  # Check account info
  python -m src.cli --account-info
        """
    )
    
    # Order parameters
    parser.add_argument("--symbol", type=str, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", type=str, 
                       choices=["MARKET", "LIMIT", "STOP_MARKET", "STOP_LIMIT"],
                       help="Order type")
    parser.add_argument("--quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (for LIMIT and STOP_LIMIT orders)")
    parser.add_argument("--stop-price", type=float, help="Stop price (for STOP orders)")
    parser.add_argument("--time-in-force", type=str, default="GTC",
                       choices=["GTC", "IOC", "FOK"],
                       help="Time in force (default: GTC)")
    
    # Account operations
    parser.add_argument("--account-info", action="store_true", 
                       help="Get account information and balances")
    parser.add_argument("--server-time", action="store_true",
                       help="Get Binance server time")
    
    # API credentials (optional, can use .env instead)
    parser.add_argument("--api-key", type=str, help="Binance API key")
    parser.add_argument("--api-secret", type=str, help="Binance API secret")
    
    return parser

def main():
    """Main CLI entry point"""
    parser = create_parser()
    args = parser.parse_args()
    
    # Check if API credentials are needed and available
    if not (args.server_time):  # server_time doesn't need credentials
        try:
            validate_config()
        except ValueError as e:
            if not (args.api_key and args.api_secret):
                print(f"Error: {e}")
                print("Please set credentials in .env file or use --api-key and --api-secret")
                sys.exit(1)
    
    # Create client/manager
    api_key = args.api_key if args.api_key else None
    api_secret = args.api_secret if args.api_secret else None
    
    # Handle server time request
    if args.server_time:
        client = BinanceAPIClient(api_key, api_secret)
        response = client.get_server_time()
        print(format_response(response))
        return
    
    # Handle account info request
    if args.account_info:
        client = BinanceAPIClient(api_key, api_secret)
        response = client.get_account_info()
        print(format_response(response))
        return
    
    # Handle order placement
    if args.symbol and args.side and args.type and args.quantity:
        manager = OrderManager(api_key, api_secret)
        
        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
            time_in_force=args.time_in_force
        )
        
        print(format_response(response))
        
        # Exit with error code if order failed
        if response.get("error"):
            sys.exit(1)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()

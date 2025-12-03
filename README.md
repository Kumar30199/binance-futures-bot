# Binance Futures Testnet Trading Bot

A comprehensive Python trading bot for Binance Futures (USDT-M) Testnet with support for multiple order types, full CLI interface, and interactive REPL UI.

## Features

- ✅ **Multiple Order Types**: MARKET, LIMIT, STOP_MARKET, STOP_LIMIT (BONUS)
- ✅ **Full CLI Interface**: Command-line interface using argparse
- ✅ **Interactive REPL UI**: Menu-driven interface in `app.py` (BONUS)
- ✅ **Complete Logging**: All API requests, responses, and errors logged
- ✅ **Input Validation**: Comprehensive validation for all order parameters
- ✅ **Error Handling**: Robust error handling with detailed messages
- ✅ **Unit Tests**: Comprehensive test suite with mocks (BONUS)
- ✅ **Clean Architecture**: Modular, reusable code structure
- ✅ **HMAC SHA256 Signatures**: Secure authenticated API calls
- ✅ **Testnet Only**: Safe testing environment with no real funds

## Project Structure

```
binance-futures-bot/
├── README.md                          # This file
├── .gitignore                         # Git ignore rules
├── requirements.txt                   # Python dependencies
├── .env.example                       # Environment variables template
├── docs/
│   └── design.md                      # Architecture documentation
├── src/
│   ├── __init__.py                    # Package initialization
│   ├── config.py                      # Configuration settings
│   ├── logger_setup.py                # Logging configuration
│   ├── utils.py                       # Utility functions (signatures, validation)
│   ├── api_client.py                  # Binance API client
│   ├── orders.py                      # Order management
│   ├── cli.py                         # CLI interface
│   └── app.py                         # Interactive REPL UI
├── tests/
│   ├── test_utils.py                  # Unit tests for utilities
│   └── test_api_client_mock.py        # Mock API tests
├── examples/
│   └── sample_commands.sh             # Sample CLI commands
├── scripts/
│   └── run_example.sh                 # Quick start script
├── logs/                              # Log files directory
└── submission/
    └── grading_notes.md               # Notes for graders

```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Binance Testnet API Keys

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures/BTCUSDT)
2. Log in or create an account (uses GitHub authentication)
3. Click on "API Key" at the bottom of the page
4. Generate a new API Key and Secret
5. Save both values securely

### 3. Configure Environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your API credentials:

```
BINANCE_TESTNET_API_KEY=your_api_key_here
BINANCE_TESTNET_API_SECRET=your_api_secret_here
```

## Usage

### Option 1: CLI Interface

Use the command-line interface for scripting and automation:

```bash
# Market buy order
python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Limit sell order
python -m src.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000

# Stop market sell
python -m src.cli --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 45000

# Stop limit buy (BONUS)
python -m src.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 51000 --stop-price 50000

# Check account info
python -m src.cli --account-info

# Check server time
python -m src.cli --server-time
```

### Option 2: Interactive REPL UI

Use the menu-driven interface for interactive trading:

```bash
python -m src.app
```

This launches an interactive menu where you can:
- Place orders step-by-step
- View account information
- Check server time
- Navigate with number keys

### Running Tests

```bash
# Run all tests
python -m unittest discover tests

# Run specific test file
python -m unittest tests.test_utils
python -m unittest tests.test_api_client_mock
```

## Logging

All operations are logged to timestamped files in the `logs/` directory:

- **File Logs**: Detailed logs with timestamps (`logs/binance_bot_YYYYMMDD_HHMMSS.log`)
- **Console Logs**: Simplified logs for immediate feedback
- **Request/Response Logging**: All API calls logged with parameters and responses
- **Error Logging**: Detailed error messages and stack traces

## Order Types

### MARKET Orders
Execute immediately at current market price.
```bash
python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Orders
Execute only at specified price or better.
```bash
python -m src.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

### STOP_MARKET Orders
Trigger a market order when stop price is reached.
```bash
python -m src.cli --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 45000
```

### STOP_LIMIT Orders (BONUS)
Trigger a limit order when stop price is reached.
```bash
python -m src.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 51000 --stop-price 50000
```

## Examples

See `examples/sample_commands.sh` for a complete set of example commands.

## Documentation

- **[Design Documentation](docs/design.md)**: Architecture, API flow, and technical details
- **[Grading Notes](submission/grading_notes.md)**: Instructions for evaluators

## Security

- **Testnet Only**: This bot connects only to Binance Testnet (no real funds)
- **API Keys**: Store credentials in `.env` file (never commit to version control)
- **HMAC SHA256**: All requests signed with secure HMAC SHA256 signatures
- **No Key Logging**: API secrets are never logged or displayed

## Disclaimer

**This software is for educational and testing purposes only.** It connects exclusively to the Binance Futures **TESTNET** environment. Always verify you are using testnet credentials and never run trading bots with real funds without thorough testing and risk management.

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions:
1. Check the logs in `logs/` directory
2. Review `docs/design.md` for architecture details
3. See `submission/grading_notes.md` for troubleshooting

---

**Author**: Trading Bot Developer  
**Version**: 1.0.0  
**Testnet URL**: https://testnet.binancefuture.com

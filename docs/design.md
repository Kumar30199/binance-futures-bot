# Design Documentation

## Architecture Overview

This trading bot follows a modular, layered architecture for maintainability and testability.

### System Architecture

```
┌─────────────────────────────────────────────┐
│          User Interfaces                     │
│                                              │
│  ┌──────────────┐      ┌──────────────┐    │
│  │   CLI        │      │   REPL UI    │    │
│  │   (cli.py)   │      │   (app.py)   │    │
│  └──────┬───────┘      └──────┬───────┘    │
│         │                      │             │
└─────────┼──────────────────────┼────────────┘
          │                      │
          ▼                      ▼
┌─────────────────────────────────────────────┐
│        Business Logic Layer                  │
│                                              │
│  ┌─────────────────────────────────────┐   │
│  │      OrderManager (orders.py)        │   │
│  │  - Market orders                     │   │
│  │  - Limit orders                      │   │
│  │  - Stop market orders                │   │
│  │  - Stop limit orders (BONUS)         │   │
│  └──────────────┬──────────────────────┘   │
│                 │                            │
└─────────────────┼────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│         API Client Layer                     │
│                                              │
│  ┌─────────────────────────────────────┐   │
│  │   BinanceAPIClient (api_client.py)   │   │
│  │  - Request signing (HMAC SHA256)     │   │
│  │  - HTTP communication                │   │
│  │  - Error handling                    │   │
│  └──────────────┬──────────────────────┘   │
│                 │                            │
└─────────────────┼────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│         Utility Layer                        │
│                                              │
│  ┌──────────────┐  ┌──────────────────────┐│
│  │   Utils      │  │   Logger Setup       ││
│  │ - Signatures │  │ - File logging       ││
│  │ - Validation │  │ - Console logging    ││
│  │ - Formatting │  │                      ││
│  └──────────────┘  └──────────────────────┘│
│                                              │
└─────────────────────────────────────────────┘
                  │
                  ▼
        ┌────────────────────┐
        │  Binance API       │
        │  (Testnet)         │
        └────────────────────┘
```

## Component Details

### 1. Configuration Layer (`config.py`)

**Purpose**: Centralized configuration management

**Key Features**:
- Environment variable loading
- API endpoint definitions
- Validation constants
- Configuration validation

**Design Decision**: Using environment variables via `.env` file ensures sensitive credentials are never hardcoded and can be easily changed without modifying code.

### 2. Logging Layer (`logger_setup.py`)

**Purpose**: Comprehensive logging for debugging and audit trails

**Features**:
- Dual output (file + console)
- Timestamped log files
- Different verbosity levels
- Structured log format

**Log File Naming**: `binance_bot_YYYYMMDD_HHMMSS.log`

**Design Decision**: Separate file and console handlers allow detailed file logs while keeping console output concise.

### 3. Utility Layer (`utils.py`)

**Purpose**: Reusable helper functions

**Functions**:
- `generate_signature()`: Creates HMAC SHA256 signatures
- `get_timestamp()`: Returns current timestamp in milliseconds
- `create_query_string()`: URL-encodes parameters
- `validate_order_params()`: Validates all order inputs
- `format_response()`: Pretty-prints JSON responses

**Design Decision**: Separating utilities makes them easily testable and reusable across modules.

### 4. API Client Layer (`api_client.py`)

**Purpose**: Low-level HTTP communication with Binance API

**Responsibilities**:
- Request authentication (HMAC signing)
- HTTP request/response handling
- Error parsing and logging
- Session management

**Key Methods**:
- `_sign_request()`: Adds timestamp and signature to requests
- `_send_request()`: Handles HTTP communication
- `get_server_time()`: Public endpoint (no auth)
- `get_account_info()`: Authenticated endpoint
- `get_exchange_info()`: Get trading rules

**Design Decision**: Centralized signing logic ensures consistent authentication across all requests.

### 5. Order Management Layer (`orders.py`)

**Purpose**: Business logic for different order types

**Order Types Supported**:
1. **MARKET**: Immediate execution at current price
2. **LIMIT**: Execution at specified price or better
3. **STOP_MARKET**: Market order triggered at stop price
4. **STOP_LIMIT**: Limit order triggered at stop price (BONUS)

**Convenience Methods**:
- `market_buy()` / `market_sell()`
- `limit_buy()` / `limit_sell()`
- `stop_market_buy()` / `stop_market_sell()`
- `stop_limit_buy()` / `stop_limit_sell()` (BONUS)

**Design Decision**: High-level convenience methods make common operations simple while generic `place_order()` allows full flexibility.

### 6. CLI Interface (`cli.py`)

**Purpose**: Command-line interface for scripting and automation

**Features**:
- Argument parsing with argparse
- Comprehensive help messages
- Example commands in help text
- Input validation
- Exit codes for automation

**UsagePatterns**:
```bash
# Positional-style command
python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Information queries
python -m src.cli --account-info
python -m src.cli --server-time
```

**Design Decision**: Using argparse provides automatic help generation, type checking, and a standard CLI experience.

### 7. Interactive UI (`app.py`)

**Purpose**: User-friendly REPL interface for manual trading (BONUS)

**Features**:
- Menu-driven navigation
- Step-by-step order placement
- Input validation with retry
- Formatted output
- Error handling

**Menu Structure**:
```
1. Place Market Order
2. Place Limit Order
3. Place Stop Market Order
4. Place Stop Limit Order (BONUS)
5. Check Account Info
6. Check Server Time
0. Exit
```

**Design Decision**: REPL UI is ideal for exploration and learning, while CLI is better for automation.

## API Call Flow

### 1. Order Placement Flow

```
User Input
   │
   ▼
Validate Parameters (utils.validate_order_params)
   │
   ▼
Build Order Parameters (orders.place_order)
   │
   ▼
Add Timestamp (api_client._sign_request)
   │
   ▼
Generate Query String (utils.create_query_string)
   │
   ▼
Generate HMAC SHA256 Signature (utils.generate_signature)
   │
   ▼
Add Signature to Parameters
   │
   ▼
Send HTTP POST Request (api_client._send_request)
   │
   ▼
Log Request (logger)
   │
   ▼
Receive Response
   │
   ▼
Parse JSON Response
   │
   ▼
Log Response (logger)
   │
   ▼
Return to User
```

### 2. Signature Generation

Binance API requires HMAC SHA256 signatures for authenticated endpoints.

**Algorithm**:
```
1. Create query string: "symbol=BTCUSDT&side=BUY&type=MARKET&quantity=0.001&timestamp=1234567890"
2. Generate HMAC: HMAC-SHA256(query_string, API_SECRET)
3. Convert to hex: signature = hex(hmac_result)
4. Append to query string: query_string + "&signature=" + signature
```

**Implementation**:
```python
def generate_signature(secret_key, query_string):
    return hmac.new(
        secret_key.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
```

**Security**: API secret never leaves the application and is never logged.

### 3. Order Type Flows

#### Market Order
```
Parameters: symbol, side, quantity
Process: Execute immediately at current market price
API Params: {symbol, side, type=MARKET, quantity}
```

#### Limit Order
```
Parameters: symbol, side, quantity, price
Process: Place order in order book at specified price
API Params: {symbol, side, type=LIMIT, quantity, price, timeInForce}
```

#### Stop Market Order
```
Parameters: symbol, side, quantity, stop_price
Process: Trigger market order when stop price is reached
API Params: {symbol, side, type=STOP_MARKET, quantity, stopPrice}
```

#### Stop Limit Order (BONUS)
```
Parameters: symbol, side, quantity, price, stop_price
Process: Trigger limit order when stop price is reached
API Params: {symbol, side, type=STOP_LIMIT, quantity, price, stopPrice, timeInForce}
```

## Error Handling

### 1. Input Validation Errors
- **Where**: `utils.validate_order_params()`
- **Handling**: Return error message before API call
- **Example**: "Quantity must be greater than 0"

### 2. HTTP Errors
- **Where**: `api_client._send_request()`
- **Handling**: Catch exceptions, parse error response, log details
- **Example**: {"error": True, "code": -2015, "message": "Invalid API-key"}

### 3. Network Errors
- **Where**: `api_client._send_request()`
- **Handling**: Catch connection exceptions, return error dict
- **Example**: {"error": True, "message": "Connection timeout"}

### 4. API Errors
- **Where**: Response parsing
- **Handling**: Parse Binance error codes, provide meaningful messages
- **Common Codes**:
  - `-1003`: Too many requests
  - `-2015`: Invalid API key
  - `-1121`: Invalid symbol

## Testing Strategy

### 1. Unit Tests (`tests/test_utils.py`)
- Test signature generation
- Test timestamp generation
- Test query string creation
- Test parameter validation
- Test all validation edge cases

### 2. Mock Tests (`tests/test_api_client_mock.py`)
- Mock HTTP responses
- Test request signing
- Test error handling
- Test response parsing

**Why Mocking**: Avoids dependency on external API, faster execution, controls test scenarios.

## Limitations

1. **Testnet Only**: Only works with testnet API (security feature)
2. **No Order Cancellation**: Current version doesn't support order cancellation or modification
3. **No Position Management**: Doesn't track or manage open positions
4. **No Market Data**: Doesn't fetch or display market prices
5. **Synchronous Only**: No async/await support for concurrent operations
6. **No Rate Limiting**: No built-in rate limit handling (testnet has lower limits)

## Future Improvements

1. **Order Management**:
   - Cancel/modify existing orders
   - Query order status
   - Order history

2. **Position Management**:
   - View open positions
   - Close positions
   - Set stop-loss/take-profit

3. **Market Data**:
   - Real-time price feeds
   - Order book depth
   - Recent trades

4. **Advanced Features**:
   - Portfolio tracking
   - P&L calculation
   - Risk management
   - Trading strategies

5. **Technical Improvements**:
   - Async/await for better performance
   - WebSocket support for real-time data
   - Rate limit handling
   - Retry logic with exponential backoff
   - Database for order history

6. **User Experience**:
   - Web UI (Flask/FastAPI)
   - Real-time notifications
   - Charts and analytics
   - Configuration profiles

## Performance Considerations

- **Request Latency**: ~200-500ms per API call (network dependent)
- **Logging Overhead**: Minimal (~1-2ms per log entry)
- **Signature Generation**: ~0.1ms (HMAC SHA256 is fast)
- **Bottleneck**: Network I/O (API calls)

## Security Best Practices

1. **Never Commit `.env`**: Gitignored to prevent credential exposure
2. **Testnet Only**: Hardcoded testnet URL prevents mainnet accidents
3. **No Secret Logging**: API secrets excluded from logs
4. **HMAC SHA256**: Industry-standard signing algorithm
5. **HTTPS Only**: All API calls use HTTPS
6. **Minimal Permissions**: API keys should have minimal required permissions

---

**Document Version**: 1.0.0  
**Last Updated**: 2025-12-04  
**Author**: Trading Bot Developer

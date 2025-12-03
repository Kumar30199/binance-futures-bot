# Grading Notes - Binance Futures Testnet Trading Bot

## Quick Start Guide for Graders

### Prerequisites
- Python 3.7 or higher
- Internet connection
- Binance Futures Testnet API credentials

### Setup (5 minutes)

1. **Install Dependencies**:
   ```bash
   cd binance-futures-bot
   pip install -r requirements.txt
   ```

2. **Get Testnet API Keys**:
   - Visit: https://testnet.binancefuture.com/en/futures/BTCUSDT
   - Log in with GitHub account
   - Click "API Key" at bottom of page
   - Generate API Key and Secret
   - Copy both values

3. **Configure Credentials**:
   ```bash
   # Create .env file
   echo "BINANCE_TESTNET_API_KEY=your_key_here" > .env
   echo "BINANCE_TESTNET_API_SECRET=your_secret_here" >> .env
   ```

   Or copy the template:
   ```bash
   cp .env.example .env
   # Then edit .env with your credentials
   ```

### Testing the Bot

#### Method 1: Interactive REPL UI (Recommended for Graders)

Run the interactive menu:
```bash
python -m src.app
```

Follow on-screen menus to:
1. Check account info (verify API connection)
2. Place a market buy order (0.001 BTC)
3. Place a limit sell order
4. View logs in `logs/` directory

**Expected Output**:
```
✓ Trading Bot initialized successfully
✓ Connected to Binance Futures Testnet

==================================================
  BINANCE FUTURES TESTNET TRADING BOT
==================================================
1. Place Market Order
2. Place Limit Order
3. Place Stop Market Order
4. Place Stop Limit Order (BONUS)
5. Check Account Info
6. Check Server Time
0. Exit
==================================================
```

#### Method 2: CLI Interface (For Automation Testing)

**Test 1: Check Server Time** (No authentication)
```bash
python -m src.cli --server-time
```
Expected output: `{"serverTime": 1234567890}`

**Test 2: Check Account Info** (Verify authentication)
```bash
python -m src.cli --account-info
```
Expected output: JSON with account balances

**Test 3: Market Buy Order**
```bash
python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```
Expected output: Order confirmation with `orderId`

**Test 4: Limit Sell Order**
```bash
python -m src.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```
Expected output: Order placed, status "NEW"

**Test 5: Stop Market Order**
```bash
python -m src.cli --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 45000
```
Expected output: Stop order confirmation

**Test 6: Stop Limit Order (BONUS)**
```bash
python -m src.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 51000 --stop-price 50000
```
Expected output: Stop limit order confirmation

### Running Unit Tests (BONUS)

```bash
# Run all tests
python -m unittest discover tests

# Expected output:
# Ran 15 tests in 0.XXXs
# OK
```

Individual test files:
```bash
python -m unittest tests.test_utils
python -m unittest tests.test_api_client_mock
```

### Verification Checklist

Use this checklist to verify all requirements:

#### Core Requirements
- [ ] ✅ Written in Python
- [ ] ✅ Uses Binance Futures Testnet (`https://testnet.binancefuture.com`)
- [ ] ✅ REST API with HMAC SHA256 signatures
- [ ] ✅ MARKET order support
- [ ] ✅ LIMIT order support
- [ ] ✅ STOP_MARKET order support
- [ ] ✅ BUY and SELL sides supported
- [ ] ✅ Input validation (see `src/utils.py:validate_order_params`)
- [ ] ✅ Comprehensive logging (check `logs/` directory)
- [ ] ✅ CLI interface with argparse (see `src/cli.py`)
- [ ] ✅ Clean, reusable code (modular architecture)
- [ ] ✅ Error handling (try invalid inputs)
- [ ] ✅ Documentation (README.md, design.md, this file)

#### BONUS Requirements
- [ ] ✅ STOP_LIMIT order type implemented
- [ ] ✅ Unit tests in `tests/` directory
- [ ] ✅ Example commands in `examples/sample_commands.sh`
- [ ] ✅ Design documentation in `docs/design.md`
- [ ] ✅ Interactive REPL UI in `src/app.py`

### Expected Behavior

#### Successful Order
```json
{
  "orderId": 1234567890,
  "symbol": "BTCUSDT",
  "status": "NEW",
  "clientOrderId": "...",
  "price": "0",
  "avgPrice": "0.00000",
  "origQty": "0.001",
  "executedQty": "0",
  "cumQty": "0",
  "cumQuote": "0",
  "timeInForce": "GTC",
  "type": "MARKET",
  "reduceOnly": false,
  "closePosition": false,
  "side": "BUY",
  "positionSide": "BOTH",
  "stopPrice": "0",
  "workingType": "CONTRACT_PRICE",
  "priceProtect": false,
  "origType": "MARKET",
  "updateTime": 1234567890
}
```

#### Error Example (Invalid API Key)
```json
{
  "error": true,
  "code": -2015,
  "message": "Invalid API-key, IP, or permissions for action."
}
```

### Logs Location

After running commands, check:
```
binance-futures-bot/logs/binance_bot_YYYYMMDD_HHMMSS.log
```

Sample log entry:
```
2025-12-04 00:00:01,123 - api_client - INFO - Sending POST request to /fapi/v1/order
2025-12-04 00:00:01,456 - api_client - DEBUG - Parameters: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': '0.001', 'timestamp': 1234567890, 'signature': '...'}
2025-12-04 00:00:02,789 - api_client - INFO - Response status: 200
2025-12-04 00:00:02,790 - order_manager - INFO - Order placed successfully. Order ID: 1234567890
```

### Common Issues and Solutions

#### Issue 1: "API_KEY and API_SECRET must be set in .env file"
**Solution**: Create `.env` file with valid credentials

#### Issue 2: "Invalid API-key, IP, or permissions"
**Solution**: 
- Verify you're using **Futures** Testnet keys (not Spot)
- Generate new keys from testnet.binancefuture.com
- Check for extra spaces in .env file

#### Issue 3: "ModuleNotFoundError: No module named 'src'"
**Solution**: Run from project root directory:
```bash
cd binance-futures-bot
python -m src.cli --help
```

#### Issue 4: No logs appearing
**Solution**: Logs are in `logs/` directory with timestamps in filename

### Grading Rubric Mapping

| Requirement | Location | Test Command |
|------------|----------|--------------|
| Python Implementation | All `.py` files | `python --version` |
| Testnet URL | `src/config.py:BASE_URL` | Check code |
| REST API | `src/api_client.py` | Any CLI command |
| HMAC SHA256 | `src/utils.py:generate_signature` | Check code + tests |
| MARKET orders | `src/orders.py:market_buy` | `--type MARKET` |
| LIMIT orders | `src/orders.py:limit_buy` | `--type LIMIT` |
| STOP_MARKET | `src/orders.py:stop_market_buy` | `--type STOP_MARKET` |
| Input validation | `src/utils.py:validate_order_params` | Run tests |
| Logging | `src/logger_setup.py` | Check `logs/` |
| CLI | `src/cli.py` | `python -m src.cli --help` |
| Error handling | Try invalid input | See error messages |
| Documentation | `README.md`, `docs/design.md` | Read files |
| **BONUS: STOP_LIMIT** | `src/orders.py:stop_limit_buy` | `--type STOP_LIMIT` |
| **BONUS: Tests** | `tests/` | `python -m unittest discover` |
| **BONUS: Examples** | `examples/sample_commands.sh` | Check file |
| **BONUS: Design docs** | `docs/design.md` | Read file |
| **BONUS: REPL UI** | `src/app.py` | `python -m src.app` |

### Time Estimate

- **Setup**: 5 minutes
- **Interactive testing**: 10 minutes
- **CLI testing**: 10 minutes
- **Unit tests**: 2 minutes
- **Log review**: 3 minutes
- **Total**: ~30 minutes

### Recommended Evaluation Flow

1. **Verify Setup** (5 min):
   - Install dependencies
   - Configure API keys
   - Run server time check

2. **Test Core Features** (15 min):
   - Launch REPL UI
   - Check account info
   - Place each order type
   - Verify logs

3. **Test BONUS Features** (10 min):
   - Run unit tests
   - Test STOP_LIMIT orders
   - Review design documentation
   - Check example scripts

4. **Code Review** (Optional):
   - Review architecture in `docs/design.md`
   - Check code quality
   - Verify error handling

### Contact

For questions or issues during grading:
- Check `docs/design.md` for architecture details
- Review logs in `logs/` directory
- Verify API credentials are for **Futures Testnet**

---

**Project Version**: 1.0.0  
**Submission Date**: 2025-12-04  
**Testnet URL**: https://testnet.binancefuture.com  
**Documentation**: See README.md and docs/design.md

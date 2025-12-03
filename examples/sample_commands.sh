#!/bin/bash

# Sample CLI Commands for Binance Futures Testnet Bot
# Make sure to set up your .env file before running these commands

echo "=== Binance Futures Testnet Bot - Sample Commands ==="
echo ""

# Check server time (no authentication needed)
echo "1. Checking server time..."
python -m src.cli --server-time
echo ""

# Check account info
echo "2. Checking account information..."
python -m src.cli --account-info
echo ""

# Market Buy Order
echo "3. Market Buy Order (0.001 BTC)..."
python -m src.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
echo ""

# Market Sell Order
echo "4. Market Sell Order (0.001 BTC)..."
python -m src.cli --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
echo ""

# Limit Buy Order
echo "5. Limit Buy Order (0.001 BTC at $50000)..."
python -m src.cli --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
echo ""

# Limit Sell Order
echo "6. Limit Sell Order (0.001 BTC at $51000)..."
python -m src.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 51000
echo""

# Stop Market Sell Order
echo "7. Stop Market Sell Order (0.001 BTC, stop at $45000)..."
python -m src.cli --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 45000
echo ""

# Stop Limit Buy Order (BONUS)
echo "8. Stop Limit Buy Order (0.001 BTC, stop at $50000, limit at $51000)..."
python -m src.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 51000 --stop-price 50000
echo ""

echo "=== All sample commands completed ==="

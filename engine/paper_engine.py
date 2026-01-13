import json
import os
from datetime import datetime

PORTFOLIO_PATH = 'data/portfolio.json'

def load_portfolio():
    """Initializes a portfolio if it doesn't exist."""
    if not os.path.exists('data'):
        os.makedirs('data')
    
    if not os.path.exists(PORTFOLIO_PATH):
        initial_data = {
            "USDT": 10000.0,
            "BTC": 0.0,
            "ETH": 0.0,
            "trades": []
        }
        with open(PORTFOLIO_PATH, 'w') as f:
            json.dump(initial_data, f)
        return initial_data
    
    with open(PORTFOLIO_PATH, 'r') as f:
        return json.load(f)

def save_portfolio(data):
    with open(PORTFOLIO_PATH, 'w') as f:
        json.dump(data, f, indent=4)

def simulate_trade(side, symbol, price, amount_usdt, route_details=""):
    portfolio = load_portfolio()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Simple logic for paper trading
    if side == "buy":
        if portfolio["USDT"] >= amount_usdt:
            portfolio["USDT"] -= amount_usdt
            # e.g., BTC/USDT -> asset is BTC
            asset = symbol.split('/')[0] 
            portfolio[asset] = portfolio.get(asset, 0) + (amount_usdt / price)
            portfolio["trades"].append({
                "time": timestamp, "type": "BUY", "symbol": symbol, 
                "price": price, "value": amount_usdt, "route": route_details
            })
    
    elif side == "sell":
        asset = symbol.split('/')[0]
        if portfolio.get(asset, 0) > 0:
            sale_value = portfolio[asset] * price
            portfolio["USDT"] += sale_value
            portfolio[asset] = 0
            portfolio["trades"].append({
                "time": timestamp, "type": "SELL", "symbol": symbol, 
                "price": price, "value": sale_value, "route": route_details
            })
    
    save_portfolio(portfolio)
    return portfolio
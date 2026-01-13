import requests

def get_usd_inr_rate():
    """Fetches real-time USD/INR. Jan 2026 average: ~90.21."""
    # Free API: https://www.exchangerate-api.com/
    url = "https://v6.exchangerate-api.com/v6/YOUR_API_KEY/latest/USD"
    try:
        response = requests.get(url, timeout=5)
        return response.json()['conversion_rates']['INR']
    except:
        return 90.21 # Fallback

def calculate_real_inr_profit(buy_price, sell_price, amount_usdt, usd_inr_rate):
    """Refined for India 2026: Includes 1% TDS and 30% VDA Tax."""
    # 1. Fees (0.1% per side)
    fees = (amount_usdt * 0.001) + (amount_usdt * (sell_price/buy_price) * 0.001)
    
    # 2. Sell Value & TDS
    sell_value_usdt = (amount_usdt / buy_price) * sell_price
    tds_deduction = sell_value_usdt * 0.01  # 1% TDS on total sale
    
    # 3. Tax on Profit (30% VDA Tax)
    raw_profit = sell_value_usdt - amount_usdt
    vda_tax = max(0, raw_profit * 0.30)
    
    net_profit_usdt = raw_profit - fees - tds_deduction - vda_tax
    return {
        "profit_inr": round(net_profit_usdt * usd_inr_rate, 2),
        "roi": round((net_profit_usdt / amount_usdt) * 100, 2)
    }

def get_real_buy_price(order_book, amount_usdt):
    """Calculates VWAP by traversing the order book asks."""
    remaining_usdt = amount_usdt
    total_volume = 0
    for price, volume in order_book['asks']:
        level_cost = price * volume
        if remaining_usdt <= level_cost:
            total_volume += remaining_usdt / price
            remaining_usdt = 0
            break
        total_volume += volume
        remaining_usdt -= level_cost
    return amount_usdt / total_volume if total_volume > 0 else 0
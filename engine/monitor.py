import asyncio
import ccxt.async_support as ccxt # Async version for speed

async def fetch_exchange_price(exchange_id, symbol):
    """Fetches the latest ticker from a specific exchange."""
    exchange_class = getattr(ccxt, exchange_id)
    exchange = exchange_class()
    try:
        ticker = await exchange.fetch_ticker(symbol)
        await exchange.close()
        return {
            "exchange": exchange_id,
            "ask": ticker['ask'], # Price to BUY
            "bid": ticker['bid'], # Price to SELL
            "last": ticker['last']
        }
    except Exception as e:
        await exchange.close()
        return None

async def get_all_prices(symbol, exchange_list):
    tasks = [fetch_exchange_price(ex, symbol) for ex in exchange_list]
    results = await asyncio.gather(*tasks)
    return [r for r in results if r is not None]
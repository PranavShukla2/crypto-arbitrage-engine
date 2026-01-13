# ArbFlow: Crypto Arbitrage Engine 🚀

A real-time cryptocurrency arbitrage monitor and paper trading engine built with Python and Streamlit.

### 🌟 Features
- **Multi-Exchange Monitoring:** Real-time price tracking across Binance, Kraken, and Bybit.
- **Indian Tax Logic:** Automatically calculates net profit after 1% TDS and 30% VDA tax (2026 norms).
- **Slippage Protection:** VWAP-based order book analysis to ensure realistic profit estimates.
- **Paper Trading Ledger:** Virtual wallet to test strategies without financial risk.

### 🚧 Work in Progress
- [ ] WebSocket integration for sub-second latency.
- [ ] Triangular arbitrage pathfinding (e.g., USDT -> ETH -> BTC -> USDT).
- [ ] Live Plotly charts for USD/INR volatility.

### 🛠️ Tech Stack
- **Python** (Core Logic)
- **Streamlit** (Dashboard)
- **CCXT** (Exchange API)
- **Asyncio** (Concurrency)
import streamlit as st
import pandas as pd
import asyncio
from engine.monitor import get_all_prices
from engine.paper_engine import load_portfolio, simulate_trade
from engine.calculator import calculate_real_inr_profit, get_usd_inr_rate

# --- GLOBAL CONFIGURATION ---
st.set_page_config(page_title="ArbFlow Dashboard", layout="wide")

st.title("🚀 ArbFlow: Crypto Arbitrage Engine")
st.write("Real-time cross-exchange monitoring with Indian tax and Forex logic.")

# --- SIDEBAR: VIRTUAL WALLET ---
with st.sidebar:
    st.header("💰 Virtual Wallet")
    portfolio = load_portfolio()
    inr_rate = get_usd_inr_rate()
    
    # High-visibility metrics
    st.metric("Balance (USDT)", f"${portfolio['USDT']:,.2f}")
    st.metric("Live USD/INR", f"₹{inr_rate:.2f}")
    
    st.divider()
    trade_amt = st.number_input("Trade Size (USDT)", min_value=10, value=1000)
    st.caption("Note: Calculations include 1% TDS and 30% VDA Tax.")

# --- MAIN INTERFACE ---
tab1, tab2 = st.tabs(["📊 Market Scanner", "📜 Trade Ledger"])

with tab1:
    st.subheader("Identify Opportunities")
    symbol = st.selectbox("Select Asset Pair", ["BTC/USDT", "ETH/USDT", "SOL/USDT"])
    
    if st.button("Scan Exchanges"):
        with st.spinner("Analyzing Binance, Kraken, and Bybit..."):
            # Fetch data from monitor.py
            prices = asyncio.run(get_all_prices(symbol, ["binance", "kraken", "bybit"]))
            df = pd.DataFrame(prices)
            
            # Identify best prices
            best_buy = df.loc[df['ask'].idxmin()]
            best_sell = df.loc[df['bid'].idxmax()]
            
            # Calculate net profit from calculator.py
            res = calculate_real_inr_profit(best_buy['ask'], best_sell['bid'], trade_amt, inr_rate)
            
            # Recommendation Display
            st.success(f"Best Route: Buy on {best_buy['exchange'].upper()} ➔ Sell on {best_sell['exchange'].upper()}")
            
            # Decision Metrics
            m1, m2, m3 = st.columns(3)
            m1.metric("Est. Net Profit", f"₹{res['profit_inr']}")
            m2.metric("Return on Investment", f"{res['roi']}%")
            m3.metric("Status", "Profitable" if res['roi'] > 0 else "No Arbitrage")
            
            # Data Table
            st.write("### Real-Time Order Book Summary")
            st.dataframe(df, use_container_width=True)
            
            # Virtual Execution
            if st.button("Confirm Virtual Execution"):
                simulate_trade("buy", symbol, best_buy['ask'], trade_amt, f"Source: {best_buy['exchange']}")
                simulate_trade("sell", symbol, best_sell['bid'], trade_amt, f"Target: {best_sell['exchange']}")
                st.success("Arbitrage loop logged in history.")
                st.balloons()

with tab2:
    st.subheader("Execution History")
    history = load_portfolio().get("trades", [])
    if history:
        st.table(pd.DataFrame(history).iloc[::-1])
    else:
        st.info("No trades executed yet. Perform a scan to find opportunities.")
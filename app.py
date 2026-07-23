import streamlit as st
import yfinance as yf
import pandas_ta as ta

st.title("📈 AI Forex Trading Bot (Free Signal)")
st.write("Market analysis, Buy/Sell signals, aur Stop Loss / Take Profit calculations.")

# Forex pairs ka dropdown
pair = st.selectbox("Forex Pair Select Karein:", ["EURUSD=X", "GBPUSD=X", "JPY=X", "AUDUSD=X"])

if st.button("Analyze Market"):
    with st.spinner('Market data fetch kar raha hai...'):
        try:
            # Data fetch karein (15 min interval)
            data = yf.download(tickers=pair, period="5d", interval="15m")
            
            # Indicators calculate karein
            data['RSI'] = ta.rsi(data['Close'], length=14)
            data['ATR'] = ta.atr(data['High'], data['Low'], data['Close'], length=14)
            
            last_row = data.iloc[-1]
            current_price = last_row['Close']
            atr = last_row['ATR']
            rsi = last_row['RSI']
            
            signal = "NEUTRAL (Market range me hai, trade mat lo)"
            sl = 0
            tp = 0
            
            # Logic: Buy/Sell based on RSI
            if rsi < 35:
                signal = "🟢 BUY (Oversold)"
                sl = current_price - (1.5 * atr)
                tp = current_price + (3.0 * atr)
            elif rsi > 65:
                signal = "🔴 SELL (Overbought)"
                sl = current_price + (1.5 * atr)
                tp = current_price - (3.0 * atr)
            
            # Display Results
            st.subheader(f"Current Price: {round(current_price, 5)}")
            st.write(f"**AI Signal:** {signal}")
            
            if "BUY" in signal or "SELL" in signal:
                col1, col2 = st.columns(2)
                col1.metric("Stop Loss (SL)", round(sl, 5))
                col2.metric("Take Profit (TP)", round(tp, 5))
            
            st.info(f"RSI Value: {round(rsi, 2)} (Below 35 is Buy, Above 65 is Sell)")
            
        except Exception as e:
            st.error("Data fetch karne me error aayi. Thodi der baad try karein.")

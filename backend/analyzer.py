import ccxt
import pandas as pd
import pandas_ta as ta
import yfinance as yf
from datetime import datetime

# MVP Halal Whitelist (Example)
HALAL_COINS = ["BTC/USDT", "ETH/USDT", "SOL/USDT", "XRP/USDT", "ADA/USDT"]
HALAL_STOCKS = ["AAPL", "MSFT", "TSLA", "GOOGL", "NVDA"]

class MarketAnalyzer:
    def __init__(self):
        self.exchange = ccxt.binance()

    def check_halal(self, symbol: str, asset_type: str = "crypto") -> bool:
        """
        Simple whitelist check for MVP.
        """
        if asset_type == "crypto":
            return symbol in HALAL_COINS
        elif asset_type == "stock":
            return symbol in HALAL_STOCKS
        return False

    def fetch_data(self, symbol: str, timeframe: str = '4h', limit: int = 100):
        """
        Fetch OHLCV data from Binance (crypto) or yfinance (stocks).
        """
        try:
            if "/" in symbol: # Crypto
                ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
                df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
                df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
                return df
            else: # Stocks
                ticker = yf.Ticker(symbol)
                df = ticker.history(period="1mo", interval="1h") # yfinance intervals differ
                return df
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")
            return None

    def analyze_symbol(self, symbol: str):
        """
        Run Technical Analysis and return a signal.
        """
        if not self.check_halal(symbol):
            return {"symbol": symbol, "action": "SKIP", "reason": "Not Halal"}

        df = self.fetch_data(symbol)
        if df is None or df.empty:
            return None

        # Technical Analysis (Simple MVP Strategy: RSI)
        # using pandas_ta if available, else manual
        # For this file, assuming pandas_ta is installed, but using manual calculation for safety if simple
        
        # Calculate RSI
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        current_rsi = df['RSI'].iloc[-1]
        current_price = df['close'].iloc[-1]

        # Logic
        action = "HOLD"
        confidence = 0.5
        tp = current_price
        sl = current_price

        if current_rsi < 30:
            action = "BUY"
            confidence = 0.8
            tp = current_price * 1.05
            sl = current_price * 0.98
        elif current_rsi > 70:
            action = "SELL"
            confidence = 0.8
            tp = current_price * 0.95
            sl = current_price * 1.02

        return {
            "symbol": symbol,
            "action": action,
            "price": current_price,
            "tp": tp,
            "sl": sl,
            "confidence": confidence,
            "is_halal": True,
            "indicator_data": {"RSI": current_rsi}
        }

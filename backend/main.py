from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Allow CORS for Vercel Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, replace with Vercel domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Signal(BaseModel):
    symbol: str
    action: str  # BUY, SELL, HOLD
    price: float
    tp: float
    sl: float
    confidence: float
    is_halal: bool

@app.get("/")
def read_root():
    return {"status": "active", "agent": "AI Trading Bot"}

@app.get("/api/signals", response_model=List[Signal])
def get_signals():
    # In a real scenario, this would loop through a watchlist
    # For MVP verification, we analyze BTC/USDT using our Analyzer
    from analyzer import MarketAnalyzer
    analyzer = MarketAnalyzer()
    
    # Analyze BTC
    btc_signal = analyzer.analyze_symbol("BTC/USDT")
    
    if btc_signal and btc_signal.get("action") != "SKIP":
        return [Signal(**btc_signal)]
    
    # Fallback if no data or error (for safety in demo)
    return [
        {
            "symbol": "BTC/USDT (Fallback)",
            "action": "HOLD",
            "price": 85000.0,
            "tp": 88000.0,
            "sl": 82000.0,
            "confidence": 0.5,
            "is_halal": True
        }
    ]

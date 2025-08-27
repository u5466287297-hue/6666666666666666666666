from fastapi import FastAPI, Request
from pydantic import BaseModel
import uvicorn
import time

app = FastAPI()

signals = []

class Signal(BaseModel):
    tag: str
    symbol: str
    tf: str
    dir: str
    price: float
    sl: float
    tp: float
    ts: int

@app.post("/webhook")
async def webhook(sig: Signal):
    sig_data = sig.dict()
    sig_data["received_at"] = int(time.time())
    signals.append(sig_data)
    return {"status": "ok", "signals_count": len(signals)}

@app.get("/signals")
async def get_signals():
    return signals

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)

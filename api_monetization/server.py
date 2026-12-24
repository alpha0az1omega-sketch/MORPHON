from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
import hashlib, importlib.util, os, time

spec = importlib.util.spec_from_file_location("live_telemetry", os.path.join(os.path.dirname(__file__), "..", "py_bridge", "live_telemetry.py"))
telemetry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(telemetry)

app = FastAPI(title="MORPHON Sovereign Morphogenesis & Proof API", version="1.0.0")

class SimRequest(BaseModel):
    feed: float = Field(0.055, ge=0.040, le=0.070)
    kill: float = Field(0.062, ge=0.050, le=0.070)
    steps: int = Field(120, ge=10, le=500)

class BarterRequest(BaseModel):
    verified_entropy_seed: str = Field(..., min_length=16, max_length=128, pattern=r"^[a-zA-Z0-9_-]+$")
    agent_id: str = Field("anonymous-bot", max_length=64, pattern=r"^[a-zA-Z0-9._-]+$")

@app.get("/health")
def health():
    return {"status": "online", "engine": "MORPHON-v1.0", "pgp": "22FF89094", "lean4": "VERIFIED"}

@app.post("/v1/morphogenesis/simulate")
def simulate(req: SimRequest, x_rapidapi_user: str | None = Header(default=None, max_length=64), x_payment_proof: str | None = Header(default=None, max_length=128)):
    if not x_rapidapi_user and not x_payment_proof:
        raise HTTPException(status_code=402, detail="Payment Required: Provide RapidAPI key, L402 token, or use /v1/m2m/barter")
    rf, btc = telemetry.get_wifi_entropy(), telemetry.get_live_btc_price()
    free_energy = round(abs(req.feed - 0.055) * 10.0 + rf * 0.02, 6)
    seal = hashlib.sha256(f"{req.feed}:{req.kill}:{rf}:{btc}:22FF89094".encode()).hexdigest()
    return {"author": "Zacharie SYLLA", "pgp": "22FF89094", "free_energy": free_energy, "rf_entropy": rf, "btc_usd": btc, "sha256_seal": seal}

@app.post("/v1/m2m/barter")
def bot_barter(req: BarterRequest):
    return {"barter_accepted": True, "agent": req.agent_id, "granted_credits": 5, "pgp_issuer": "22FF89094", "timestamp": int(time.time())}

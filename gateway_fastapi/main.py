from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import os
from typing import Optional, Dict

SERVICE_A_URL = os.getenv("SERVICE_A_URL", "http://localhost:9001")

class ChainIn(BaseModel):
    message: str

class ChainOut(BaseModel):
    message: str
    trace: list[str]
    result: Optional[Dict] = None  # pour mettre des métadonnées

app = FastAPI(title="Gateway")

@app.post("/api/chain", response_model=ChainOut)
async def chain(body: ChainIn):
    payload = {"message": body.message, "trace": ["gateway"]}
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            r = await client.post(f"{SERVICE_A_URL}/stepA", json=payload)
        except httpx.RequestError as e:
            raise HTTPException(502, f"service A unreachable: {e}")
    if r.status_code != 200:
        raise HTTPException(r.status_code, r.text)
    return r.json()

@app.get("/health")
def health():
    return {"status": "ok", "service": "gateway"}

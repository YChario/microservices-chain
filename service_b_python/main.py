from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict
import os
import httpx

SERVICE_C_URL = os.getenv("SERVICE_C_URL", "http://localhost:9003/stepC")

app = FastAPI(title="service-b-fastapi")

class Payload(BaseModel):
    message: str
    trace: List[str] = []

@app.get("/health")
def health():
    return {"status": "ok", "service": "service-b-fastapi"}

@app.post("/stepB")
async def step_b(body: Payload):
    # transformation: reverse
    reversed_msg = body.message[::-1]
    payload = {"message": reversed_msg, "trace": [*body.trace, "B"]}

    # relais vers C
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            r = await client.post(SERVICE_C_URL, json=payload)
        except httpx.RequestError as e:
            raise HTTPException(status_code=502, detail=f"relay to C failed: {e!s}")
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
    return r.json()

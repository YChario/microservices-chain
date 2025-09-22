from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="service-c-fastapi")

class Payload(BaseModel):
    message: str
    trace: list[str] = []

@app.get("/health")
def health():
    return {"status": "ok", "service": "service-c-fastapi"}

@app.post("/stepC")
def step_c(body: Payload):
    length = len(body.message)
    trace = [*body.trace, "C"]
    return {"message": body.message, "trace": trace, "result": {"length": length}}

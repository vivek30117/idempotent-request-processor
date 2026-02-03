from fastapi import FastAPI, Header, HTTPException
from typing import Optional
import time

app = FastAPI()

store = {}

@app.post("/process")
def process(payload: dict, idempotency_key: Optional[str] = Header(None)):
    if not idempotency_key:
        raise HTTPException(status_code=400, detail="Idempotency-Key required")

    if idempotency_key in store:
        return {
            "status": "DUPLICATE",
            "result": store[idempotency_key]
        }

    result = {
        "timestamp": time.time(),
        "payload": payload
    }

    store[idempotency_key] = result

    return {
        "status": "SUCCESS",
        "result": result
    }

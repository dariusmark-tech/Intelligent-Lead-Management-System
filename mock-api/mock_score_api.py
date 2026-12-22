
import hashlib
import os
import random
import secrets
import time

from fastapi import FastAPI, Request, Header, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Mock Lead Scoring API",
    description="Simulates an unreliable external lead scoring service",
    version="1.0.0"
)

# API configuration
FAIL_RATE = 0.20
MAX_PER_SECOND = 8

# Tracks requests per second
calls = {}

# API key from environment variable
API_KEY = os.getenv("LMS_SCORE_API_KEY")


@app.get("/")
async def health_check():
    return {
        "status": "online",
        "service": "Mock Lead Scoring API"
    }


@app.post("/score")
async def score(
    request: Request,
    api_key: str = Header(default="", alias="X-API-Key")
):
    # Verify API key
    if not API_KEY or not secrets.compare_digest(
        api_key, API_KEY
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )

    lead = await request.json()
    email = lead.get("email", "")

    # Count requests in the current second
    sec = int(time.time())
    calls[sec] = calls.get(sec, 0) + 1

    # Enforce rate limit
    if calls[sec] > MAX_PER_SECOND:
        return JSONResponse(
            {"error": "rate limited"},
            status_code=429,
            headers={"Retry-After": "1"}
        )

    # Always fail designated test domains
    if email.endswith("@always-fail.test"):
        return JSONResponse(
            {"error": "permanent scoring failure"},
            status_code=503
        )

    # Simulate random temporary failures
    if random.random() < FAIL_RATE:
        return JSONResponse(
            {"error": "temporarily unavailable"},
            status_code=503
        )

    # Generate a deterministic score
    base = int(
        hashlib.md5(email.encode()).hexdigest(),
        16
    ) % 100

    # Larger companies receive a bonus
    bonus = (
        15
        if lead.get("company_size", 0) >= 200
        else 0
    )

    final_score = min(100, base + bonus)

    return {
        "email": email,
        "score": final_score
    }

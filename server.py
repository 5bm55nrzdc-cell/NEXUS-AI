import os
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")
API_KEY = os.getenv("AI_API_KEY", "").strip()
BASE_URL = os.getenv("AI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
MODEL = os.getenv("AI_MODEL", "").strip()

app = FastAPI(title="NEXUS AI")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class ChatRequest(BaseModel):
    messages: list[dict[str, Any]] = Field(min_length=1, max_length=80)

@app.get("/")
async def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/status")
async def status():
    return {"configured": bool(API_KEY and MODEL), "model": MODEL or None}

@app.post("/api/chat")
async def chat(payload: ChatRequest):
    if not API_KEY or not MODEL:
        raise HTTPException(503, "Set AI_API_KEY and AI_MODEL in the server environment.")
    messages = []
    for item in payload.messages:
        role, content = item.get("role"), item.get("content")
        if role not in {"user", "assistant", "system"} or not isinstance(content, str):
            raise HTTPException(400, "Invalid message format.")
        messages.append({"role": role, "content": content[:30000]})
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                f"{BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {API_KEY}"},
                json={"model": MODEL, "messages": messages, "stream": False},
            )
            response.raise_for_status()
            data = response.json()
    except httpx.HTTPStatusError as exc:
        raise HTTPException(502, "AI provider error: " + exc.response.text[:700])
    except httpx.RequestError:
        raise HTTPException(502, "Could not connect to the AI provider.")
    try:
        answer = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise HTTPException(502, "Unexpected response from the AI provider.")
    return {"answer": answer, "model": data.get("model", MODEL)}

"""Lootix English — голосовой репетитор английского с Печенькой.

Отдельный сайт (Lootix Mini не трогает). Запуск:
    ../lootix-mini/.venv/bin/python -m uvicorn server:app --host 127.0.0.1 --port 7871

Русские реплики Печеньки озвучивает Fish Audio (тот же голос, что в Lootix Mini, ключ берётся из файла,
в чат он никогда не выводится). Английские слова произносит голос браузера, речь ученика распознаёт браузер.
Если Fish недоступен, сайт сам переходит на русский голос браузера.
"""
import hashlib
import json
import os
import time
import urllib.request
from collections import defaultdict, deque

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")
CACHE = os.path.join(HERE, "cache")
FISH_KEY = os.environ.get("FISH_KEY_FILE", os.path.join(HERE, "..", "lootix-mini", "promo", ".fish_api_key"))
FISH_VOICE = "48ec28a45588422b977a86460c11977f"
os.makedirs(CACHE, exist_ok=True)

app = FastAPI(title="Lootix English", docs_url=None, redoc_url=None, openapi_url=None)
HITS = defaultdict(deque)


@app.middleware("http")
async def guard(request: Request, call_next):
    if request.url.path.startswith("/api/"):
        ip = request.client.host if request.client else "?"
        q = HITS[ip]
        now = time.time()
        while q and now - q[0] > 60:
            q.popleft()
        if len(q) >= 90:
            return Response("Слишком много запросов, подождите минуту.", status_code=429)
        q.append(now)
    resp = await call_next(request)
    resp.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src https://fonts.gstatic.com; img-src 'self' data:; media-src 'self' blob:; connect-src 'self'; "
        "frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
    resp.headers["Permissions-Policy"] = "camera=(), microphone=(self), geolocation=(), payment=()"
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["Referrer-Policy"] = "no-referrer"
    if not request.url.path.startswith("/api/"):
        resp.headers["Cache-Control"] = "no-cache"
    return resp


class TtsIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=300)


def _fish(text):
    try:
        key = open(FISH_KEY).read().strip()
    except OSError:
        return None
    if not key:
        return None
    body = {"text": text, "reference_id": FISH_VOICE, "format": "mp3", "mp3_bitrate": 64, "latency": "balanced", "language": "ru"}
    req = urllib.request.Request("https://api.fish.audio/v1/tts", data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": "s2.1-pro-free"})
    for _ in range(2):
        try:
            return urllib.request.urlopen(req, timeout=25).read()
        except Exception:
            time.sleep(0.5)
    return None


@app.post("/api/tts")
def tts(body: TtsIn):
    text = " ".join(body.text.split())
    path = os.path.join(CACHE, hashlib.sha256(text.encode()).hexdigest() + ".mp3")
    if os.path.exists(path):                                  # фразы уроков повторяются — храним готовую озвучку
        return Response(open(path, "rb").read(), media_type="audio/mpeg")
    audio = _fish(text)
    if not audio:
        raise HTTPException(503, "Голос сейчас недоступен")
    with open(path, "wb") as f:
        f.write(audio)
    return Response(audio, media_type="audio/mpeg")


@app.get("/api/health")
def health():
    return {"ok": True, "name": "Lootix English", "fish": os.path.exists(FISH_KEY)}


app.mount("/", StaticFiles(directory=SITE, html=True), name="site")

import json
import os
import time
from pathlib import Path

import httpx
from fastapi import FastAPI, HTTPException

# === CONFIGURACIÓN (variables de entorno) ===
CLIENT_ID = os.environ.get("SHOPIFY_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("SHOPIFY_CLIENT_SECRET", "")

TOKENS_FILE = Path("tokens.json")

app = FastAPI()


async def _exchange_token(shop: str, code: str) -> str:
    """Intercambia el code por el access_token."""
    url = f"https://{shop}/admin/oauth/access_token"
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, json={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "code": code,
        })
        resp.raise_for_status()
        return resp.json()["access_token"]


def _save_token(shop: str, token: str):
    """Guarda el token en tokens.json"""
    tokens = json.loads(TOKENS_FILE.read_text()) if TOKENS_FILE.exists() else {}
    tokens[shop] = {"access_token": token, "saved_at": time.time()}
    TOKENS_FILE.write_text(json.dumps(tokens, indent=2))


@app.get("/auth/callback")
async def callback(shop: str, code: str):
    """
    Shopify redirige acá después de que el cliente autoriza.
    Intercambia el code por token y lo guarda local.
    """
    if not shop or not code:
        raise HTTPException(400, "Falta shop o code")
    
    if not CLIENT_ID or not CLIENT_SECRET:
        raise HTTPException(500, "Faltan SHOPIFY_CLIENT_ID o SHOPIFY_CLIENT_SECRET")
    
    token = await _exchange_token(shop, code)
    _save_token(shop, token)
    
    return {
        "ok": True,
        "shop": shop,
        "access_token": token,
        "saved_to": str(TOKENS_FILE.absolute())
    }

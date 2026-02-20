import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI()

app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:4173"], 
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
)

'''app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"], 
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
)'''

@app.get("/api/connection")
def connection():
    return {"message": "Correct connection"}

@app.get("/api/crypto")
async def get_crypto_price(coin: str):

    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": coin.lower(),
        "vs_currencies": "eur,usd"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    if response.status_code != 200:
        return {"error": "Error consultando CoinGecko"}

    data = response.json()

    if coin.lower() not in data:
        return {"error": "Criptomoneda no encontrada"}

    return {
        "coin": coin.capitalize(),
        "eur": data[coin.lower()]["eur"],
        "usd": data[coin.lower()]["usd"]
    }

@app.get("/api/trending")
async def get_trending():

    url = "https://api.coingecko.com/api/v3/search/trending"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code != 200:
        return {"error": "Error consultando CoinGecko"}

    data = response.json()

    coins = data.get("coins", [])[:3]

    trending_names = [coin["item"]["name"] for coin in coins]

    return trending_names

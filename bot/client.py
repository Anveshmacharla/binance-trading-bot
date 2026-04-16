from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv(override=True)

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API_KEY or API_SECRET not found. Check your .env file.")

        self.client = Client(api_key, api_secret, testnet=True)

    def create_order(self, **params):
        return self.client.futures_create_order(**params)
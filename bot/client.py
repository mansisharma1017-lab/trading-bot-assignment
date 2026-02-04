import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

def get_client():
    return Client(
        os.getenv("API_KEY"),
        os.getenv("API_SECRET"),
        testnet=True
    )

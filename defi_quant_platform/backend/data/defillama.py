
import requests
import pandas as pd

API = "https://yields.llama.fi/pools"

def fetch_pools():
    r = requests.get(API, timeout=30)
    data = r.json()["data"]
    return pd.DataFrame(data)

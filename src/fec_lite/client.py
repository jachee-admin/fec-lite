import os, requests

BASE = "https://api.open.fec.gov/v1"
KEY = os.getenv("FEC_API_KEY", "")

def get(path, **params):
    if not KEY:
        raise RuntimeError("Set FEC_API_KEY env var")
    params["api_key"] = KEY
    r = requests.get(f"{BASE}/{path.strip('/')}/", params=params, timeout=20)
    r.raise_for_status()
    return r.json()

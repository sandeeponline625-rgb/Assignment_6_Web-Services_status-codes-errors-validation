"""Small command-line client for the Kissan Direct REST service."""
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
BASE = "http://127.0.0.1:8000/api"

def call(path="/crops", method="GET", payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(BASE + path, data=data, method=method, headers={"Content-Type":"application/json"})
    try:
        with urlopen(req, timeout=5) as res:
            raw = res.read()
            print(raw.decode() if raw else f"HTTP {res.status}")
    except HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode()}")
    except URLError as e:
        print(f"Cannot connect to API: {e.reason}. Start Assignment 4 first.")

if __name__ == "__main__":
    print("1. List crops  2. Create example crop")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1": call()
    elif choice == "2":
        payload = {"farmer_name":"Demo Farmer","crop_name":"Millet","quantity_kg":120,"price_per_kg":22.0,"location":"Vadodara, Gujarat","buyer_type":"Wholesaler"}
        call("/crops", "POST", payload)
    else: print("Invalid choice")

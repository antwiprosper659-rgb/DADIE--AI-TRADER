import os
import requests

API_KEY = os.getenv("OTCHARTS_API_KEY")

url = "https://otcharts.com/v1/candles"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

params = {
    "venue": "otc",
    "symbol": "GBPUSD_otc",
    "timeframe": 300,
    "limit": 5
}

if not API_KEY:
    print("API KEY NOT FOUND")
else:
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )
    print("Status:", response.status_code)
    print(response.text)

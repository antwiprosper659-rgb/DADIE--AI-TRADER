import os
import requests

API_KEY = os.environ.get("OTCHARTS_API_KEY")

PAIR = "GBPUSD_otc"

def connect_otcharts():
    if not API_KEY:
        print("ERROR: OTCharts API key not found.")
        return

    print("DADIE AI TRADER")
    print("Connecting to OTCharts...")
    print("Pair:", PAIR)

if __name__ == "__main__":
    connect_otcharts()

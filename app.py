from flask import Flask, request, redirect
import requests
from datetime import datetime

app = Flask(__name__)

TARGET_URL = "https://forms.gle/YOUR_FORM_LINK"

@app.route("/")
def home():
    return "Tracking service running"

@app.route("/go")
def track():

    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ip = ip.split(",")[0]

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        geo = requests.get(f"http://ip-api.com/json/{ip}").json()
        city = geo.get("city") or "Unknown"
        region = geo.get("regionName") or "Unknown"
        country = geo.get("country") or "Unknown"
    except:
        city = region = country = "Unknown"

    device = request.user_agent

    print("\nVisitor Clicked")
    print("Time:", timestamp)
    print("IP:", ip)
    print("City:", city)
    print("Region:", region)
    print("Country:", country)
    print("Device:", device)

    return redirect(TARGET_URL)

if __name__ == "__main__":
    app.run()
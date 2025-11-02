import time, requests

PING_URL = "https://hyang-cafeteria-server.onrender.com/ping"

while True:
    try:
        res = requests.get(PING_URL)
        print(f"Ping sent ({res.status_code})")
    except Exception as e:
        print("Error sending ping:", e)
    time.sleep(60)

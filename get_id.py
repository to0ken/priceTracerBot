import requests
import time

TOKEN = "9066461331:AAEW5oAnJcFjH7YrECs-yBIXjWW8HFZwSks"  # твой полный токен
url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"

print("⏳ Жду сообщение от тебя. Напиши СВОЕМУ боту /start прямо сейчас...")

while True:
    data = requests.get(url).json()
    if data.get("ok") and data["result"]:
        # берём id из самого свежего сообщения
        chat_id = data["result"][-1]["message"]["chat"]["id"]
        print("\n🎉 Твой chat_id:", chat_id)
        break
    time.sleep(2)

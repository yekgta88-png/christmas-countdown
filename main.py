import os
import time
import threading
import requests
from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@Brokenmindb"
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def countdown():
    message_id = None

    while True:
        now = datetime.now(ZoneInfo("Europe/Berlin"))
        target = datetime(2026, 12, 25, tzinfo=ZoneInfo("Europe/Berlin"))
        seconds = max(0, int((target - now).total_seconds()))

        days, seconds = divmod(seconds, 86400)
        hours, seconds = divmod(seconds, 3600)
        minutes, seconds = divmod(seconds, 60)

        text = (
            "🎄 Christmas Countdown 🎄\n\n"
            f"🎅 {days} روز\n"
            f"⏰ {hours} ساعت\n"
            f"⏳ {minutes} دقیقه\n"
            f"✨ {seconds} ثانیه\n\n"
            "🎁 Until Christmas 2026!"
        )

        if message_id is None:
            result = requests.post(
                f"{URL}/sendMessage",
                json={"chat_id": CHANNEL, "text": text},
                timeout=20
            ).json()

            if result.get("ok"):
                message_id = result["result"]["message_id"]
        else:
            requests.post(
                f"{URL}/editMessageText",
                json={
                    "chat_id": CHANNEL,
                    "message_id": message_id,
                    "text": text
                },
                timeout=20
            )

        time.sleep(10)

@app.route("/")
def home():
    return "Christmas Countdown Bot is running!"

if __name__ == "__main__":
    threading.Thread(target=countdown, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

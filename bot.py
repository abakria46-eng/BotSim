import os
from flask import Flask, request

from engine import BotEngine

app = Flask(__name__)

VERIFY_TOKEN = "BotSim2026"

engine = BotEngine()


@app.route("/", methods=["GET"])
def home():
    return "BotSim is running!"


@app.route("/webhook", methods=["GET"])
def verify():
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if token == VERIFY_TOKEN:
        return challenge or ""

    return "Verification failed", 403


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}

    print(data)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )

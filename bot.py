from flask import Flask, request

from engine import BotEngine

app = Flask(__name__)

VERIFY_TOKEN = "BotSim2026"

engine = BotEngine()


@app.route("/", methods=["GET"])
def home():
    return "BotSim يعمل بنجاح."


@app.route("/webhook", methods=["GET"])
def verify():

    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if token == VERIFY_TOKEN:
        return challenge

    return "Verification failed", 403


@app.route("/webhook", methods=["POST"])
def webhook():

    data = request.get_json()

    print(data)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

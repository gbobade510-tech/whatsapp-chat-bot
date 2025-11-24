from flask import Flask, request
import requests
import os

app = Flask(__name__)

VERIFY_TOKEN = "my_verify_token_123"
WHATSAPP_TOKEN = "EAAJZBDHXjDvsBQBrwE5ZAx80lrqZAxbsos6JieHHmiqsi85NuRuPS3RwTTXyQBvZCyTYaTpZBTPK4PaRRailZCahWefGE3dOo22GIwYn45WNZCbXj9N8OUEgupW4InJrQCJfClFezX7RCGgZCWg6hwXx1ROxIjex6UDu6JeT4dFiK36hjKEWiVkvWVjd1ZBZCoPkedWhVnReiGaZA4s1vxOdkjv7DhV9zBWuyDeZAZCGamzrZB0XJSFrvIuNPvK0ILfSi6ngqIUmaTut89ZCn8AyYFVPN62OZAOC"
PHONE_NUMBER_ID = "858325327368127"

@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Verification failed", 403
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    print("Incoming data:", data)

    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        from_number = msg["from"]
        text = msg["text"]["body"]
        reply = f"Tu bola: {text}"
        send_msg(from_number, reply)
    except Exception as e:
        print("Error in webhook:", e)

    return "OK", 200


def send_msg(to, text):
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "text": {"body": text},
        "type": "text"
    }
    res = requests.post(url, headers=headers, json=payload)
    print("WhatsApp API response:", res.status_code, res.text)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
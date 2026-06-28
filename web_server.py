from flask import Flask, request, jsonify
from flask_cors import CORS

from core.brain import brain

app = Flask(__name__)
CORS(app)


# =========================
# HEALTH CHECK
# =========================
@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Saarthi AI Web Service Running"})


# =========================
# CHAT ENDPOINT
# =========================
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_input = data.get("message", "")

    if not user_input:
        return jsonify({"error": "No input provided"})

    response = brain.process(user_input)

    return jsonify({
        "user": user_input,
        "response": response
    })


# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    print("🚀 Saarthi AI Web Server Running at http://127.0.0.1:5000")
    app.run(debug=True)
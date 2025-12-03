from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)  # allow React (different port) to call this API

QUOTES = [
    "Do not watch the clock. Do what it does. Keep going.",
    "Believe you can and you're halfway there.",
    "The future depends on what you do today.",
    "Success is the sum of small efforts, repeated day in and day out.",
    "It always seems impossible until it’s done.",
    "You are never too old to set another goal or to dream a new dream."
]

@app.route("/api/quote")
def get_quote():
    quote = random.choice(QUOTES)
    return jsonify({"quote": quote})

if __name__ == "__main__":
    app.run(debug=True)

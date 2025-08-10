import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# === Environment Variables ===
ollama_url = "http://ollama:11434/api/generate"
PORT = int(os.environ.get("PORT", 5003))

# === Routes ===
@app.route("/api/generate", methods=["POST"])
def generate():
    """Proxy to Ollama container inside Docker network"""
    try:
        r = requests.post(ollama_url, json=request.get_json(), timeout=300)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/ping", methods=["GET"])
def ping():
    return "pong", 200

# === Run ===
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)

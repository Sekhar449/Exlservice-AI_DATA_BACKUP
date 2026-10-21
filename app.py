"""Local-only demo app. No external API calls or real authentication."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({
        "application": "EXL AI Intelligence Platform",
        "status": "demo",
        "message": "Synthetic AI integration test application",
        "uses_real_credentials": False
    })

@app.get("/health")
def health():
    return jsonify({"status": "ok", "environment": "synthetic-test"})

@app.get("/api/v1/demo")
def demo():
    return jsonify({
        "model": "example-llm-demo",
        "result": "This is a synthetic response. No external AI provider was contacted."
    })

if __name__ == "__main__":
    # Local development only. Do not expose this demo server to the internet.
    app.run(host="127.0.0.1", port=5000, debug=False)

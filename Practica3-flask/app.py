from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_NAME = os.environ.get("APP_NAME", "Practica3-Flask")
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")

@app.route("/")
def home():
    return jsonify({
        "app": APP_NAME,
        "version": APP_VERSION,
        "mensaje": "Flask funcionando dentro de Docker"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)

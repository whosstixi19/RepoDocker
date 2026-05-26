from flask import Flask, jsonify
import psycopg2
import os
import socket

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
DB_NAME = os.environ.get("POSTGRES_DB", "practica6")
DB_USER = os.environ.get("POSTGRES_USER", "admin")
DB_PASS = os.environ.get("POSTGRES_PASSWORD", "secret123")

def get_db():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

@app.route("/")
def home():
    return jsonify({
        "app": "Practica 6 - Docker Compose",
        "hostname": socket.gethostname(),
        "status": "corriendo"
    })

@app.route("/usuarios")
def usuarios():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, email FROM usuarios")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify([{"id": r[0], "nombre": r[1], "email": r[2]} for r in rows])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health")
def health():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close()
        conn.close()
        return jsonify({"status": "healthy", "db": "conectada"})
    except Exception as e:
        return jsonify({"status": "unhealthy", "db": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

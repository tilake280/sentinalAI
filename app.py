import os
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder=".")

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

if __name__ == "__main__":
    # Runs on http://127.0.0.1:5000
    print("Initializing SENTINEL.AI Local Engine...")
    app.run(host="127.0.0.1", port=5000, debug=True)
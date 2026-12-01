from flask import Flask, send_from_directory
import os

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def home():
    return send_from_directory(BASE, "index.html")


@app.route("/<path:filename>")
def fichiers(filename):
    return send_from_directory(BASE, filename)


if __name__ == "__main__":
    print("Frais-CI lance sur http://127.0.0.1:5000")
    app.run(debug=True, port=5000)

from flask import Flask, send_from_directory
import os

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/<path:filename>")
def fichiers(filename):
    if os.path.exists(filename):
        return send_from_directory(".", filename)
    return "Fichier non trouvé", 404


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request

APP_DIR = Path(__file__).resolve().parent
ROOT_DIR = APP_DIR.parent
DATA_PATH = APP_DIR / "data.json"
MESSAGES_PATH = Path(
    os.environ.get("MESSAGES_PATH", str(ROOT_DIR / "messages.txt"))
)

app = Flask(
    __name__,
    template_folder=str(ROOT_DIR / "templates"),
    static_folder=str(ROOT_DIR / "static"),
    static_url_path="/static",
)


def load_data() -> dict:
    with DATA_PATH.open("r", encoding="utf-8") as data_file:
        return json.load(data_file)


@app.get("/")
def portfolio():
    return render_template("index.html", data=load_data())


@app.get("/api/projects")
def projects():
    return jsonify(load_data()["projects"])


@app.get("/api/skills")
def skills():
    return jsonify(load_data()["skills"])


@app.post("/api/contact")
def contact():
    message = request.get_json(silent=True)
    if not isinstance(message, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    required_fields = ("name", "email", "message")
    if any(
        not isinstance(message.get(field), str) or not message[field].strip()
        for field in required_fields
    ):
        return jsonify({"error": "Name, email, and message are required."}), 400

    try:
        with MESSAGES_PATH.open("a", encoding="utf-8") as messages_file:
            messages_file.write(
                f"Name: {message['name']}\n"
                f"Email: {message['email']}\n"
                f"Message: {message['message']}\n"
                "---\n"
            )
    except OSError:
        app.logger.exception("Unable to persist contact message")
        return (
            jsonify(
                {
                    "error": (
                        "Messages are temporarily unavailable. "
                        "Please use the email link instead."
                    )
                }
            ),
            503,
        )

    return jsonify({"message": "Message received. Thanks for reaching out!"})

import os

from flask import Flask, render_template

app = Flask(__name__)

AUDIO_FILE = "clip.mp3"


@app.route("/")
def index():
    return render_template("index.html", audio_file=AUDIO_FILE)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)

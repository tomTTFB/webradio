from flask import Flask, render_template
from time import time
import json

app = Flask(__name__)

START = time()

DURATIONS = []

with open("tracks.json", "r") as f:
    tracks = json.load(f)
    
for i in tracks:
    DURATIONS.append(i["duration"])

def now_playing(elapsed):
    total = sum(DURATIONS)
    position = elapsed % total

    for i, duration in enumerate(DURATIONS):
        if position < duration:
            return i, position
        else:
            position -= duration

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/api/now")
def api():
    elapsed = time() - START
    song, offset = now_playing(elapsed)
    track = tracks[song]
    return {"server_time": time(), "elapsed": elapsed, "index": song, "offset": offset, "title": track["title"], "file": track["file"]}

if __name__ == '__main__':
    app.run()
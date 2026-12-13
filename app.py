from flask import Flask
from time import time
import json

app = Flask(__name__)

START = time()

# test song durations
DURATIONS = [5, 8, 6]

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
    return "Hello World!"

@app.route("/api/now")
def api():
    elapsed = time() - START
    song, offset = now_playing(elapsed)
    return {"server_time": time(), "elapsed": elapsed, "song": song, "offset": offset}

if __name__ == '__main__':
    app.run()
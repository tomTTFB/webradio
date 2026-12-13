from flask import Flask
from time import time

app = Flask(__name__)

START = time()

@app.route("/")
def hello_world():
    return "Hello World!"

@app.route("/api/now")
def api():
    elapsed = time() - START
    return {"server_time": time(), "elapsed": elapsed}

if __name__ == '__main__':
    app.run()
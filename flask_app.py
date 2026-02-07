from flask import Flask
import time

app = Flask(__name__)

@app.route("/sync")
def hello_world_sync():
    time.sleep(0.01)
    return {"Hello": "World"}
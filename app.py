from flask import Flask, request, jsonify
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app) 
# Store last command per device
COMMANDS = {}

@app.route("/push", methods=["POST"])
def push():
    data = request.json
    device_id = data.get("device_id")
    value = data.get("value")

    if not device_id or value is None:
        return jsonify(error="device_id and value required"), 400

    COMMANDS[device_id] = {
        "value": value,
        "time": datetime.now().isoformat()
    }

    return jsonify(status="STORED", device=device_id, value=value)

@app.route("/pull", methods=["GET"])
def pull():
    device_id = request.args.get("device_id")

    if not device_id:
        return jsonify(error="device_id required"), 400

    cmd = COMMANDS.pop(device_id, None)

    if not cmd:
        return jsonify({})

    return jsonify(cmd)

@app.route("/")
def home():
    return "Render Broker Running"

@app.route("/health")
def health():
    return "OK"

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  

STATE_FILE = r"C:\Temp\clash_state.json"

@app.route('/state')
def get_state():
    """Serve the state file as JSON"""
    try:
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE, 'r') as f:
                state = json.load(f)
            return jsonify(state)
        else:
            return jsonify({"elixir": 0, "hand": ["", "", "", ""]}), 200
    except Exception as e:
        print(f"Error reading state: {e}")
        return jsonify({"elixir": 0, "hand": ["", "", "", ""]}), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)

import os
import requests
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder="../Frontend", static_url_path="/")
CORS(app)  # Enable CORS for all routes

NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")
NASA_API_URL = "https://api.nasa.gov/planetary/apod"

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/apod', methods=['GET'])
def get_apod():
    date = request.args.get('date')
    if not date:
        return jsonify({"error": "Date parameter is required"}), 400

    params = {
        "api_key": NASA_API_KEY,
        "date": date
    }

    try:
        # verify=False is used temporarily to handle SSLCertVerificationError on some local machines
        response = requests.get(NASA_API_URL, params=params, verify=False)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        status_code = response.status_code if hasattr(response, 'status_code') else 500
        error_msg = response.json().get('error', {}).get('message', str(e)) if hasattr(response, 'json') and response.text else str(e)
        return jsonify({"error": error_msg}), status_code

if __name__ == '__main__':
    app.run(debug=True, port=5000)

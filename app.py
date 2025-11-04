from flask import Flask, jsonify, send_from_directory, request
from pathlib import Path
import os
import sys
import argparse
import socket
import random

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = Flask(__name__)
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True


@app.route("/")
def serve_smoke_test():
    base_dir = Path(__file__).resolve().parent
    return send_from_directory(base_dir, "test_index.html")


@app.route("/api/health")
def health_check():
    return jsonify({"status": "ok"})


def find_free_port():
    # Try to find a free port by binding to port 0
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]


def parse_args():
    parser = argparse.ArgumentParser(description="Run Carpool Backend Flask Server")
    parser.add_argument("--host", type=str, default="0.0.0.0", help="Host to listen on")
    parser.add_argument("--port", type=int, help="Port to listen on")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    # Determine port precedence: CLI arg > PREVIEW_SERVER_PORT > PORT > random free port
    port = (
        args.port
        or int(os.getenv("PREVIEW_SERVER_PORT", 0))
        or int(os.getenv("PORT", 0))
        or find_free_port()
    )
    host = args.host

    # Run Flask app with debug=False to avoid multiprocessing semaphore leaks
    app.run(host=host, port=port, debug=False)
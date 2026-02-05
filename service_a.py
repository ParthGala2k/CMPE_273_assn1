"""
Service A (Echo API) - Runs on localhost:8080
Endpoints:
  GET /health -> {"status": "ok"}
  GET /echo?msg=hello -> {"echo": "hello"}
"""

import time
import logging
from flask import Flask, request, jsonify

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | SERVICE_A | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.before_request
def before_request():
    """Store request start time for latency calculation."""
    request.start_time = time.time()


@app.after_request
def after_request(response):
    """Log request details after each request."""
    latency_ms = (time.time() - request.start_time) * 1000
    logger.info(
        f"endpoint={request.path} | method={request.method} | "
        f"status={response.status_code} | latency={latency_ms:.2f}ms"
    )
    return response


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})


@app.route('/echo', methods=['GET'])
def echo():
    """Echo endpoint - returns the message passed in query parameter."""
    msg = request.args.get('msg', '')
    if not msg:
        return jsonify({"error": "Missing 'msg' query parameter"}), 400
    return jsonify({"echo": msg})


if __name__ == '__main__':
    logger.info("Starting Service A (Echo API) on http://localhost:8080")
    app.run(host='localhost', port=8080, debug=False)

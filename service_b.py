"""
Service B (Client) - Runs on localhost:8081
Endpoints:
  GET /health -> {"status": "ok"}
  GET /call-echo?msg=hello -> calls Service A /echo and returns combined response
"""

import time
import logging
import requests
from flask import Flask, request, jsonify

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | SERVICE_B | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Service A configuration
SERVICE_A_URL = "http://localhost:8080"
TIMEOUT_SECONDS = 3  # Timeout when calling Service A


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


@app.route('/call-echo', methods=['GET'])
def call_echo():
    """
    Calls Service A's /echo endpoint and returns a combined response.
    Returns 503 if Service A is unavailable.
    """
    msg = request.args.get('msg', '')
    if not msg:
        return jsonify({"error": "Missing 'msg' query parameter"}), 400

    try:
        logger.info(f"Calling Service A at {SERVICE_A_URL}/echo?msg={msg}")

        start_time = time.time()
        response = requests.get(
            f"{SERVICE_A_URL}/echo",
            params={"msg": msg},
            timeout=TIMEOUT_SECONDS
        )
        call_latency_ms = (time.time() - start_time) * 1000

        logger.info(
            f"Service A responded | status={response.status_code} | "
            f"call_latency={call_latency_ms:.2f}ms"
        )

        if response.status_code == 200:
            service_a_data = response.json()
            return jsonify({
                "service_b_received": msg,
                "service_a_response": service_a_data,
                "call_latency_ms": round(call_latency_ms, 2)
            })
        else:
            return jsonify({
                "error": "Service A returned an error",
                "status_code": response.status_code
            }), 502

    except requests.exceptions.Timeout:
        logger.error(f"Service A timeout after {TIMEOUT_SECONDS}s")
        return jsonify({
            "error": "Service A timeout",
            "message": f"Request timed out after {TIMEOUT_SECONDS} seconds"
        }), 503

    except requests.exceptions.ConnectionError:
        logger.error("Service A is unavailable (connection refused)")
        return jsonify({
            "error": "Service A unavailable",
            "message": "Could not connect to Service A"
        }), 503

    except requests.exceptions.RequestException as e:
        logger.error(f"Service A request failed: {str(e)}")
        return jsonify({
            "error": "Service A request failed",
            "message": str(e)
        }), 503


if __name__ == '__main__':
    logger.info("Starting Service B (Client) on http://localhost:8081")
    logger.info(f"Will call Service A at {SERVICE_A_URL}")
    app.run(host='localhost', port=8081, debug=False)

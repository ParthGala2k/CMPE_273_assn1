# Distributed Echo System - CMPE 273 Lab 1

A minimal distributed system with two services communicating over HTTP.

## Architecture

- **Service A (Echo API)** - `localhost:8080` - Accepts messages and echoes them back
- **Service B (Client)** - `localhost:8081` - Calls Service A and returns combined responses

## How to Run Locally

### Prerequisites
- Python 3.10+
- Git

### Setup

1. Clone the repository and navigate to the project directory:
   ```bash
   cd distributed_sys_assn1
   ```

2. Create and activate a virtual environment:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Services

**Terminal 1 - Start Service A:**
```bash
python service_a.py
```

**Terminal 2 - Start Service B:**
```bash
python service_b.py
```

### Testing the Endpoints

```bash
# Service A health check
curl http://localhost:8080/health

# Service A echo
curl "http://localhost:8080/echo?msg=hello"

# Service B health check
curl http://localhost:8081/health

# Service B calling Service A
curl "http://localhost:8081/call-echo?msg=hello"
```

## Success + Failure Proof

### Success Case (Both Services Running)

<!-- INSERT YOUR SCREENSHOT HERE -->
![Success Case](screenshots/service_a_response_1.png)
![Success Case](screenshots/service_a_response_2.png)
![Success Case](screenshots/service_b_response_1.png)
![Success Case](screenshots/service_b_response_2.png)

### Failure Case (Service A Stopped)

<!-- INSERT YOUR SCREENSHOT HERE -->
![Failure Case](screenshots/service_a_stopped.png)

## What Makes This Distributed?

This system demonstrates key distributed computing principles despite running on localhost. **Service A and Service B operate as independent processes** with separate memory spaces, communicating exclusively over HTTP network calls rather than shared memory or function calls. Each service can be started, stopped, and crash independently. When Service A goes down, Service B continues running and gracefully handles the failure by returning a 503 error. This mirrors real-world distributed systems where services run on different machines: the network boundary between them introduces latency, potential failures, and the need for timeouts.

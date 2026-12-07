
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest
import logging
import time

app = Flask(__name__)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

logger = logging.getLogger(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter(
    'task_manager_requests_total',
    'Total number of HTTP requests'
)
ERROR_COUNT = Counter(
    'task_manager_errors_total',
    'Total number of HTTP errors'
)

REQUEST_LATENCY = Histogram(
    'task_manager_request_duration_seconds',
    'HTTP request duration in seconds'
)
@app.after_request
def after_request(response):
    REQUEST_COUNT.inc()

    # Count HTTP errors
    if response.status_code >= 400:
        ERROR_COUNT.inc()

    duration = time.time() - request.start_time
    REQUEST_LATENCY.observe(duration)

    logger.info(
        "HTTP request",
        extra={
            "method": request.method,
            "path": request.path,
            "status": response.status_code,
            "duration": duration
        }
    )

    return responsedocker stop grafana

# In-memory task storage
tasks = []
next_id = 1


@app.before_request
def before_request():
    request.start_time = time.time()


@app.after_request
def after_request(response):
    REQUEST_COUNT.inc()

    duration = time.time() - request.start_time
    REQUEST_LATENCY.observe(duration)

    logger.info(
        "HTTP request",
        extra={
            "method": request.method,
            "path": request.path,
            "status": response.status_code,
            "duration": duration
        }
    )

    return response


@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "application": "TaskManagerAPI",
        "student": "BERKAY_BOLAT"
    }), 200


@app.route('/tasks', methods=['GET'])
def get_tasks():
    logger.info("Task list requested")
    return jsonify(tasks), 200


@app.route('/tasks', methods=['POST'])
def create_task():
    global next_id

    data = request.get_json(silent=True)

    if not data or not data.get('title'):
        logger.warning("Task creation failed: missing title")
        return jsonify({
            "error": "Task title is required"
        }), 400

    task = {
        "id": next_id,
        "title": data['title'],
        "completed": False
    }

    tasks.append(task)
    next_id += 1

    logger.info("Task created: %s", task['id'])

    return jsonify(task), 201


@app.route('/metrics', methods=['GET'])
def metrics():
    return generate_latest(), 200, {
        "Content-Type": "text/plain; version=0.0.4"
    }


if __name__ == '__main__':
    logger.info("TaskManagerAPI starting")
    app.run(host='0.0.0.0', port=5000, debug=False)


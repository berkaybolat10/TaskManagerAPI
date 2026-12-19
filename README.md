# TaskManagerAPI

## 1. Project Overview

TaskManagerAPI is a small RESTful web application developed using Python and Flask. It allows users to manage tasks through HTTP requests.

The project demonstrates how a Python application can be packaged, deployed, tested, and monitored using modern DevOps tools.

## 2. Features

- REST API developed with Flask.
- Health check endpoint to verify application availability.
- Task management through API endpoints.
- Automated testing with pytest.
- Application metrics collection using Prometheus.
- Monitoring and visualization with Grafana.
- Containerization using Docker.
- Automated CI pipeline using GitHub Actions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| pytest | Automated testing |
| Docker | Application containerization |
| Docker Compose | Managing multiple services |
| GitHub Actions | Continuous Integration |
| Prometheus | Metrics collection |
| Grafana | Monitoring and visualization |

## 4. Project Structure

```text
TaskManagerAPI/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── TaskManagerAPI.py
├── test_api.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── grafana-dashboard-backup.json
├── .gitignore
└── README.md
```

## 5. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/berkaybolat10/TaskManagerAPI.git
cd TaskManagerAPI
```

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

## 6. Running the Application

Run the Flask application:

```bash
python TaskManagerAPI.py
```

The application runs on:

```text
http://localhost:5000
```

### Available Endpoints

| Endpoint | Description |
|---|---|
| `/health` | Checks application health |
| `/tasks` | Provides access to task management |
| `/metrics` | Exposes application metrics |

## 7. Docker Deployment

Build and start the application and monitoring services using Docker Compose:

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

The services use the following ports:

- TaskManagerAPI: `5000`
- Prometheus: `9090`
- Grafana: `3000`

To stop the services:

```bash
docker compose down
```

## 8. Monitoring with Prometheus and Grafana

Prometheus collects application metrics from the API's metrics endpoint.

Grafana visualizes the collected metrics through a monitoring dashboard.

The dashboard includes panels for:

- API availability
- Total HTTP requests
- Total Task Manager Errors
- HTTP requests per second
- Average Response Time
- Request Volume (Last 5 Minutes)
  
Prometheus interface:

`http://localhost:9090`

Grafana interface:

`http://localhost:3000`

## 9. Continuous Integration with GitHub Actions

GitHub Actions is used to automate the CI pipeline.

The workflow is triggered when code is pushed to the `main` branch or when a pull request is created.

The pipeline performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Starts the Flask API.
5. Runs automated tests.
6. Builds the Docker image.

This process helps verify the application before changes are integrated into the project.

## 10. Author

Developed as part of the Software Deployment and Maintenance course (ESOF401).



import requests

BASE_URL = "http://127.0.0.1:5000"


def test_health():
    response = requests.get(f"{BASE_URL}/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"

    print("Health test passed!")


def test_create_task():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={"title": "Testing API"}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Testing API"
    assert data["completed"] is False

    print("Create task test passed!")


def test_get_tasks():
    response = requests.get(f"{BASE_URL}/tasks")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    

    print("Get tasks test passed!")


def test_invalid_task():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={}
    )

    assert response.status_code == 400

    print("Invalid task test passed!")


if __name__ == "__main__":
    test_health()
    test_create_task()
    test_get_tasks()
    test_invalid_task()

    print("\nAll API tests passed!")

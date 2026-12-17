
from fastapi.testclient import TestClient
from app import app, tasks

client = TestClient(app)

# Clear tasks before every test
def setup_function():
    tasks.clear()


def test_add_task():
    response = client.post("/tasks", json={
        "task_id": 1,
        "title": "Python Task",
        "description": "Testing FastAPI",
        "status": "pending"
    })

    assert response.status_code == 200
    assert response.json()["task"]["title"] == "Python Task"


def test_get_all_tasks():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Python Task",
        "description": "Testing",
        "status": "pending"
    })

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_task_not_found():
    response = client.get("/tasks/99")

    assert response.status_code == 404


def test_filter_tasks():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Python Task",
        "description": "Testing",
        "status": "pending"
    })

    response = client.get("/tasks?status=pending")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_task_status():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Python Task",
        "description": "Testing",
        "status": "pending"
    })

    response = client.patch(
        "/tasks/1/status?status=completed"
    )

    assert response.status_code == 200
    assert response.json()["task"]["status"] == "completed"

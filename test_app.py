import pytest
import requests
from uuid import UUID

BASE_URL = "http://127.0.0.1:5000"

task_id = None  


def test_health_check():
    resp = requests.get(f"{BASE_URL}/")
    assert resp.status_code == 200
    data = resp.json()
    assert data["health"] == "ok"


def test_create_task():
    global task_id
    data = {"title": "Test Task", "description": "This is a test task."}
    response = requests.post(f"{BASE_URL}/task", json=data)
    assert response.status_code == 201
    task_id = response.json()["data"]["id"]  
    assert UUID(task_id) 


def test_list_tasks():
    response = requests.get(f"{BASE_URL}/tasks")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert isinstance(data["data"], list)


def test_get_task():
    global task_id
    response = requests.get(f"{BASE_URL}/task/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["id"] == task_id


def test_update_task():
    global task_id
    data = {"title": "Task Atualizada", "description": "Descrição atualizada"}
    response = requests.patch(f"{BASE_URL}/task/{task_id}", json=data)
    assert response.status_code == 200
    result = response.json()
    assert result["data"]["title"] == "Task Atualizada"


def test_delete_task():
    global task_id
    response = requests.delete(f"{BASE_URL}/task/{task_id}")
    assert response.status_code == 204

    response = requests.get(f"{BASE_URL}/task/{task_id}")
    assert response.status_code == 404

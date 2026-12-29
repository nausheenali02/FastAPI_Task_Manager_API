
def test_create_task(client):
    response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Build REST API",
            "priority": "High"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn FastAPI"
    assert response.json()["priority"] == "High"


def test_get_tasks(client):
    client.post("/tasks/", json={"title": "Task One"})

    response = client.get("/tasks/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_task_by_id(client):
    created = client.post(
        "/tasks/",
        json={"title": "Task Details"}
    )

    task_id = created.json()["id"]
    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Task Details"


def test_update_task(client):
    created = client.post(
        "/tasks/",
        json={"title": "Old Task"}
    )

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task(client):
    created = client.post(
        "/tasks/",
        json={"title": "Delete Me"}
    )

    task_id = created.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204


def test_invalid_title(client):
    response = client.post(
        "/tasks/",
        json={"title": "AI"}
    )

    assert response.status_code == 422


def test_invalid_priority(client):
    response = client.post(
        "/tasks/",
        json={
            "title": "Invalid Priority",
            "priority": "Urgent"
        }
    )

    assert response.status_code == 422


def test_task_not_found(client):
    response = client.get("/tasks/9999")

    assert response.status_code == 404

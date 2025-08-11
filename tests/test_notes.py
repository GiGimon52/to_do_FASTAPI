import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_note():
    response = client.post("/notes", json={"title": "Тест", "content": "Контент теста"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Тест"
    assert data["content"] == "Контент теста"
    assert "id" in data

def test_get_notes():
    response = client.get("/notes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_single_note():
    # сначала создаём заметку
    new_note = client.post("/notes", json={"title": "Одна", "content": "Одна заметка"}).json()
    note_id = new_note["id"]

    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["id"] == note_id

def test_update_note():
    note = client.post("/notes", json={"title": "Старая", "content": "Контент"}).json()
    note_id = note["id"]

    response = client.put(f"/notes/{note_id}", json={"title": "Новая", "content": "Новый контент"})
    assert response.status_code == 200
    updated = response.json()
    assert updated["title"] == "Новая"

def test_delete_note():
    note = client.post("/notes", json={"title": "Удалить", "content": "Удалить контент"}).json()
    note_id = note["id"]

    delete_response = client.delete(f"/notes/{note_id}")
    assert delete_response.status_code == 200

    get_response = client.get(f"/notes/{note_id}")
    assert get_response.status_code == 404

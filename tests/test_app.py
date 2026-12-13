import os
import pytest
from fastapi.testclient import TestClient

os.environ["DB_PATH"] = "test_students.db"

from app.main import app
from app.database import init_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_and_teardown():
    if os.path.exists("test_students.db"):
        os.remove("test_students.db")
    init_db()
    yield
    if os.path.exists("test_students.db"):
        os.remove("test_students.db")

def test_add_student():
    res = client.post("/students", json={"name": "John Doe", "roll_no": "12345", "department": "BSE"})
    assert res.status_code == 201
    assert res.json()["name"] == "John Doe"

def test_view_students():
    client.post("/students", json={"name": "John Doe", "roll_no": "12345", "department": "BSE"})
    res = client.get("/students")
    assert res.status_code == 200
    assert len(res.json()) == 1

def test_update_student():
    created = client.post("/students", json={"name": "John Doe", "roll_no": "12345", "department": "BSE"}).json()
    res = client.put(f"/students/{created['id']}", json={"name": "Jane Doe", "roll_no": "12345", "department": "CSE"})
    assert res.status_code == 200
    assert res.json()["name"] == "Jane Doe"

def test_delete_student():
    created = client.post("/students", json={"name": "John Doe", "roll_no": "12345", "department": "BSE"}).json()
    res = client.delete(f"/students/{created['id']}")
    assert res.status_code == 200
    assert client.get("/students").json() == []
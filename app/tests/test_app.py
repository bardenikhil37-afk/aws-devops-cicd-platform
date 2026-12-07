import pytest
from app import create_app


@pytest.fixture()
def client(tmp_path):
    db_path = tmp_path / "test.db"

    app = create_app({
        "TESTING": True,
        "DATABASE": str(db_path),
        "SECRET_KEY": "test-secret"
    })

    return app.test_client()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Employee Management System" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_add_employee(client):
    response = client.post("/add", data={
        "name": "Rahul",
        "email": "rahul@example.com",
        "department": "IT"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Rahul" in response.data


def test_add_duplicate_email(client):
    data = {
        "name": "Rahul",
        "email": "rahul@example.com",
        "department": "IT"
    }

    client.post("/add", data=data)

    response = client.post(
        "/add",
        data={
            "name": "Amit",
            "email": "rahul@example.com",
            "department": "HR"
        },
        follow_redirects=True
    )

    assert b"This email already exists." in response.data

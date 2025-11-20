import pytest
from app import app
from database import get_db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["DATABASE"] = "instance/test.db"
    with app.test_client() as client:
        with app.app_context():  # важливо!
            yield client


def setup_test_db():
    # Створюємо базу всередині app context
    with app.app_context():
        db = get_db()
        db.execute("DROP TABLE IF EXISTS bookings")
        db.execute("""
            CREATE TABLE bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                guests INTEGER NOT NULL,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                table_id INTEGER NOT NULL
            )
        """)
        db.commit()


def test_index_page(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.data.decode("utf-8")
    assert "Дата" in html or "час" in html


def test_hall_without_params(client):
    response = client.get("/hall")
    assert response.status_code == 302


def test_hall_with_params(client):
    setup_test_db()
    response = client.get("/hall?date=2025-11-20&time=18:00")
    assert response.status_code == 200
    html = response.data.decode("utf-8")
    assert "Схема залу" in html


def test_booking_page_valid(client):
    response = client.get("/booking?table=3&date=2025-11-20&time=18:00")
    assert response.status_code == 200
    html = response.data.decode("utf-8")
    assert "Столик" in html


def test_booking_page_invalid(client):
    response = client.get("/booking?table=999")
    assert response.status_code == 400


def test_success_add(client):
    setup_test_db()
    data = {
        "name": "Тест",
        "phone": "12345",
        "guests": "3",
        "date": "2025-11-20",
        "time": "18:00",
        "table_id": "5"
    }
    response = client.post("/success", data=data)
    assert response.status_code == 200
    html = response.data.decode("utf-8")
    assert "Успішно заброньовано" in html


def test_prevent_duplicate(client):
    setup_test_db()

    data = {
        "name": "Аліса",
        "phone": "111",
        "guests": "2",
        "date": "2025-11-20",
        "time": "18:00",
        "table_id": "7"
    }

    res1 = client.post("/success", data=data)
    res2 = client.post("/success", data=data)

    assert res1.status_code == 200
    assert res2.status_code == 400

    html = res2.data.decode("utf-8")
    assert "вже заброньований" in html

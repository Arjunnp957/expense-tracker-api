"""
test_app.py
-----------
Test suite for the Smart Expense Tracker API.

Run with: pytest
"""

import os
import sys
import json
import pytest

# Make sure we can import app.py from the src/ folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import storage  # noqa: E402
import app as app_module  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    """
    Provides a Flask test client, using a temporary JSON file
    for storage so tests never touch real data.
    """
    temp_data_file = tmp_path / "expenses.json"
    temp_data_file.write_text("[]")

    monkeypatch.setattr(storage, "DATA_FILE", str(temp_data_file))

    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as client:
        yield client


def add_sample_expense(client, title="Coffee", amount=4.5, category="Food", date="2026-01-15"):
    return client.post(
        "/expenses",
        data=json.dumps({"title": title, "amount": amount, "category": category, "date": date}),
        content_type="application/json",
    )


# ---------- Add expense ----------

def test_add_expense_success(client):
    response = add_sample_expense(client)
    data = response.get_json()

    assert response.status_code == 201
    assert data["title"] == "Coffee"
    assert data["amount"] == 4.5
    assert data["category"] == "Food"
    assert data["date"] == "2026-01-15"
    assert "id" in data


def test_add_expense_missing_field(client):
    response = client.post(
        "/expenses",
        data=json.dumps({"title": "Coffee", "amount": 4.5, "category": "Food"}),  # no date
        content_type="application/json",
    )
    assert response.status_code == 400
    assert "date" in response.get_json()["error"]


def test_add_expense_negative_amount(client):
    response = add_sample_expense(client, amount=-5)
    assert response.status_code == 400


def test_add_expense_invalid_date(client):
    response = add_sample_expense(client, date="15-01-2026")
    assert response.status_code == 400


def test_add_expense_non_numeric_amount(client):
    response = add_sample_expense(client, amount="five")
    assert response.status_code == 400


# ---------- View expenses ----------

def test_get_all_expenses_empty(client):
    response = client.get("/expenses")
    assert response.status_code == 200
    assert response.get_json() == []


def test_get_all_expenses_returns_added_items(client):
    add_sample_expense(client, title="Coffee", category="Food")
    add_sample_expense(client, title="Bus ticket", category="Transport")

    response = client.get("/expenses")
    data = response.get_json()

    assert response.status_code == 200
    assert len(data) == 2


def test_filter_expenses_by_category(client):
    add_sample_expense(client, title="Coffee", category="Food")
    add_sample_expense(client, title="Bus ticket", category="Transport")
    add_sample_expense(client, title="Lunch", category="food")  # different case

    response = client.get("/expenses?category=Food")
    data = response.get_json()

    assert response.status_code == 200
    assert len(data) == 2  # case-insensitive match
    titles = {e["title"] for e in data}
    assert titles == {"Coffee", "Lunch"}


def test_get_single_expense(client):
    add_response = add_sample_expense(client)
    expense_id = add_response.get_json()["id"]

    response = client.get(f"/expenses/{expense_id}")
    assert response.status_code == 200
    assert response.get_json()["id"] == expense_id


def test_get_single_expense_not_found(client):
    response = client.get("/expenses/does-not-exist")
    assert response.status_code == 404


# ---------- Totals ----------

def test_total_all_expenses(client):
    add_sample_expense(client, amount=10)
    add_sample_expense(client, amount=15.5)

    response = client.get("/expenses/total")
    data = response.get_json()

    assert response.status_code == 200
    assert data["total"] == 25.5
    assert data["count"] == 2


def test_total_by_category(client):
    add_sample_expense(client, amount=10, category="Food")
    add_sample_expense(client, amount=20, category="Transport")
    add_sample_expense(client, amount=5, category="Food")

    response = client.get("/expenses/total?category=Food")
    data = response.get_json()

    assert response.status_code == 200
    assert data["total"] == 15
    assert data["count"] == 2


def test_totals_by_category_grouping(client):
    add_sample_expense(client, amount=10, category="Food")
    add_sample_expense(client, amount=20, category="Transport")
    add_sample_expense(client, amount=5, category="Food")

    response = client.get("/expenses/totals-by-category")
    data = response.get_json()

    assert response.status_code == 200
    assert data == {"Food": 15, "Transport": 20}


# ---------- Delete expense ----------

def test_delete_expense(client):
    add_response = add_sample_expense(client)
    expense_id = add_response.get_json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 200

    get_response = client.get(f"/expenses/{expense_id}")
    assert get_response.status_code == 404


def test_delete_nonexistent_expense(client):
    response = client.delete("/expenses/does-not-exist")
    assert response.status_code == 404


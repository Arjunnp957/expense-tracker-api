import uuid
from datetime import datetime

from flask import Flask, jsonify, request

from storage import load_expenses, save_expenses

app = Flask(__name__)


def is_valid_date(date_str):
    """Check the date is a real date in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


def validate_expense_payload(data):
    """
    Validate incoming expense data.
    Returns an error message string if invalid, or None if valid.
    """
    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    required_fields = ["title", "amount", "category", "date"]
    for field in required_fields:
        if field not in data:
            return f"Missing required field: '{field}'."

    if not isinstance(data["title"], str) or not data["title"].strip():
        return "'title' must be a non-empty string."

    if not isinstance(data["amount"], (int, float)) or isinstance(data["amount"], bool):
        return "'amount' must be a number."
    if data["amount"] <= 0:
        return "'amount' must be greater than 0."

    if not isinstance(data["category"], str) or not data["category"].strip():
        return "'category' must be a non-empty string."

    if not is_valid_date(data["date"]):
        return "'date' must be in YYYY-MM-DD format."

    return None


@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json(silent=True)

    error = validate_expense_payload(data)
    if error:
        return jsonify({"error": error}), 400

    expenses = load_expenses()

    new_expense = {
        "id": str(uuid.uuid4()),
        "title": data["title"].strip(),
        "amount": round(float(data["amount"]), 2),
        "category": data["category"].strip(),
        "date": data["date"],
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return jsonify(new_expense), 201


@app.route("/expenses", methods=["GET"])
def get_expenses():
    expenses = load_expenses()

    category = request.args.get("category")
    if category:
        expenses = [e for e in expenses if e["category"].lower() == category.lower()]

    return jsonify(expenses), 200


@app.route("/expenses/total", methods=["GET"])
def get_total():
    expenses = load_expenses()

    category = request.args.get("category")
    if category:
        expenses = [e for e in expenses if e["category"].lower() == category.lower()]

    total = round(sum(e["amount"] for e in expenses), 2)

    response = {"total": total, "count": len(expenses)}
    if category:
        response["category"] = category

    return jsonify(response), 200


@app.route("/expenses/totals-by-category", methods=["GET"])
def get_totals_by_category():
    expenses = load_expenses()

    totals = {}
    for e in expenses:
        cat = e["category"]
        totals[cat] = round(totals.get(cat, 0) + e["amount"], 2)

    return jsonify(totals), 200


@app.route("/expenses/<expense_id>", methods=["GET"])
def get_expense(expense_id):
    expenses = load_expenses()
    for e in expenses:
        if e["id"] == expense_id:
            return jsonify(e), 200
    return jsonify({"error": f"Expense with id '{expense_id}' not found."}), 404


@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expenses = load_expenses()
    remaining = [e for e in expenses if e["id"] != expense_id]

    if len(remaining) == len(expenses):
        return jsonify({"error": f"Expense with id '{expense_id}' not found."}), 404

    save_expenses(remaining)
    return jsonify({"message": f"Expense '{expense_id}' deleted."}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
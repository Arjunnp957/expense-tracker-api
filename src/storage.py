import json
import os

# Path to the JSON file that acts as our "database"
DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "expenses.json")


def _ensure_data_file():
    """Create the data file (and folder) if they don't exist yet."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)


def load_expenses():
    """Return the list of all expenses stored in the JSON file."""
    _ensure_data_file()
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    """Overwrite the JSON file with the given list of expenses."""
    _ensure_data_file()
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)
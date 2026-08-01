# Smart Expense Tracker API

A simple REST API for tracking personal expenses, built with Flask. Supports adding, viewing, filtering, deleting expenses, and calculating totals (overall and by category). Data is persisted to a local JSON file — no database required.

## What I built

- `src/storage.py` — handles reading/writing expenses to `data/expenses.json`
- `src/app.py` — Flask app defining all API routes, with input validation
- `tests/test_app.py` — pytest test suite covering all endpoints (happy paths + error cases)

### Endpoints

| Method | Endpoint                          | Description                                  |
|--------|------------------------------------|-----------------------------------------------|
| POST   | `/expenses`                       | Add a new expense                             |
| GET    | `/expenses`                       | View all expenses (optional `?category=`)     |
| GET    | `/expenses/<id>`                  | View a single expense                         |
| DELETE | `/expenses/<id>`                  | Delete an expense                             |
| GET    | `/expenses/total`                 | Total of all expenses (optional `?category=`) |
| GET    | `/expenses/totals-by-category`    | Totals grouped by category                    |

An expense has: `id` (auto-generated UUID), `title`, `amount`, `category`, `date` (YYYY-MM-DD).

## Installation

From the project root:

\`\`\`bash
python -m venv venv
\`\`\`

**Windows:**
\`\`\`bash
venv\Scripts\Activate.ps1
\`\`\`

**Mac/Linux:**
\`\`\`bash
source venv/bin/activate
\`\`\`

Then install dependencies:

\`\`\`bash
pip install -r requirements.txt
\`\`\`

## Running the server

\`\`\`bash
cd src
python app.py
\`\`\`

The server runs at `http://127.0.0.1:5000`.

## Running the tests

From the project root (with the virtual environment active):

\`\`\`bash
pytest tests -v
\`\`\`

All 15 tests should pass.

## Example usage

\`\`\`bash
curl -X POST http://127.0.0.1:5000/expenses \
  -H "Content-Type: application/json" \
  -d '{"title": "Coffee", "amount": 4.5, "category": "Food", "date": "2026-01-15"}'

curl http://127.0.0.1:5000/expenses

curl http://127.0.0.1:5000/expenses/total

curl "http://127.0.0.1:5000/expenses/total?category=Food"

curl http://127.0.0.1:5000/expenses/totals-by-category
\`\`\`

## Notes

- Data is stored in `data/expenses.json`, created automatically on first run.
- Category filtering is case-insensitive.
- See `AI_NOTES.md` for details on how AI tools were used in building this project.
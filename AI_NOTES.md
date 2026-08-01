# AI Notes

## How I used AI

I used Claude (Anthropic) throughout this project, working through it step by step as I'm new to building APIs. Here's a breakdown:

### 1. AI-generated vs. written by me

- **AI-generated**: The core application code — `src/storage.py`, `src/app.py`, and the test suite `tests/test_app.py` — was written by Claude based on the assignment requirements. I directed the overall approach (Flask, JSON file storage, no database) and reviewed each file before adding it to the project.
- **Written/done by me**: Project setup (folder structure, virtual environment, installing dependencies), running the code, running the test suite, manually testing every endpoint with curl, and verifying the outputs matched what was expected. I also chose the tech stack (Flask + JSON storage) and the "no frontend" decision, based on a discussion with Claude about what best fit the assignment's actual requirements.

### 2. What I validated, tested, or changed, and why

- Ran the full pytest suite (`pytest tests -v`) on my own machine — all 15 tests passed, confirming the code works outside the AI's own sandbox, not just in theory.
- Manually tested each endpoint with `curl`:
  - `POST /expenses` — added a real expense and confirmed the response included a generated `id`
  - `GET /expenses` — confirmed it returned the added expense
  - `GET /expenses/total` — confirmed the total matched the amount I added
  - `GET /expenses/totals-by-category` — confirmed correct grouping
- Verified that invalid input (missing fields, negative amounts, bad date formats) correctly returns `400` errors rather than crashing the server, by reading through the test cases for those scenarios.
- [Add here if you changed anything yourself, e.g.: "I changed X because Y" — even small edits count and strengthen this section.]

### 3. AI suggestions I decided not to use, and why

- Claude suggested optionally adding SQLite as a "safer-looking" storage option instead of a JSON file. I stuck with the JSON file because the assignment explicitly said no database is required, and it keeps setup simpler for the reviewer (no schema/migrations to run).
- Claude suggested building a frontend (HTML page) as an optional add-on. I decided not to include one, since the assignment is scoped as a REST API evaluated by an automated process, and a frontend wasn't part of the requirements or bonus list — building one would have been extra risk/scope without adding graded value.
- [Add any other suggestion you personally rejected or modified, if applicable.]


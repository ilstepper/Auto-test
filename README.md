# Bumbleby Auto-test

Selenium-based end-to-end tests for the Neapro QA environment.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then fill in real values
```

## Configuration

All credentials and test data are loaded from environment variables (or a `.env` file).
See `.env.example` for the full list of required and optional variables.

**Required** variables (the script will fail without them):

| Variable | Description |
|---|---|
| `QA_USER_EMAIL` | Student account email |
| `QA_USER_PASSWORD` | Student account password |
| `QA_ADMIN_EMAIL` | Admin panel email |
| `QA_ADMIN_PASSWORD` | Admin panel password |

## Running

```bash
python "Bumbleby auto-test.py"
```

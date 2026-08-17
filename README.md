# Reqres API Contract Test Suite (Python + Pytest)

Automated API tests against [reqres.in](https://reqres.in), a public mock
REST API built for practicing API testing.

## Coverage
- Response schema and status code validation (GET list, GET single)
- Resource creation (POST), update (PUT), deletion (DELETE)
- Negative cases: 404 on nonexistent resource, empty-payload handling

7 test cases covering the CRUD contract, status codes, and edge cases.

## Run locally
```bash
pip install -r requirements.txt
pytest tests/ -v
```

## CI
Tests run automatically on every push/PR via GitHub Actions
(`.github/workflows/tests.yml`).

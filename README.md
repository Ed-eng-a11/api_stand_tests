# Urban Grocers API: user creation tests (`firstName`)

[![checks](https://github.com/Ed-eng-a11/api_stand_tests/actions/workflows/checks.yml/badge.svg)](https://github.com/Ed-eng-a11/api_stand_tests/actions/workflows/checks.yml)

A practice project from the TripleTen QA Engineering bootcamp (Sprint 8). It contains automated API tests in Python (`requests` + `pytest`) for the `firstName` field of the create-user endpoint (`POST /api/v1/users/`). It was also my first Git workflow exercise: commits, a `develop` branch, a merge and a rebase.

## What is tested

The allowed `firstName` is 2 to 15 Latin letters.

| # | Case | `firstName` | Expected |
|---|------|-------------|----------|
| 1 | Minimum length | `"Aa"` | `201`, token returned, user stored once in the users table |
| 2 | Maximum length | 15 letters | `201`, token returned, user stored once in the users table |
| 3 | Below minimum | `"A"` | `400` + validation message |
| 4 | Above maximum | 16 letters | `400` + validation message |
| 5 | Contains a space | `"A Aaa"` | `400` + validation message |
| 6 | Special characters | `"№%@",` | `400` + validation message |
| 7 | Digits | `"123"` | `400` + validation message |
| 8 | Parameter missing | *(no key)* | `400` + "not all required parameters were passed" message |
| 9 | Empty string | `""` | `400` + "not all required parameters were passed" message |
| 10 | Wrong type | `12` | `400` |

The positive tests also check persistence. They download the server's users table (`user_model.csv`) and confirm that the new user's row appears exactly once.

## How to run

```bash
pip install -r requirements.txt
export URL_SERVICE="https://<your-server>.containerhub.tripleten-services.com"   # PowerShell: $env:URL_SERVICE = "..."
pytest -v
```

## Structure

```
configuration.py         # server URL (URL_SERVICE env var) and API paths
data.py                  # headers and request bodies
sender_stand_request.py  # HTTP request functions (docs, logs, users table, create user, kits)
create_user_test.py      # 10 test cases
```

The graded project that builds on this one is [urban-grocers-api-tests](https://github.com/Ed-eng-a11/urban-grocers-api-tests).

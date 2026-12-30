![ AI Career Companion ](docs/banner.svg)

![Python 3.11](https://img.shields.io/badge/Python-3.11-122660?style=flat-square) ![FastAPI backend](https://img.shields.io/badge/FastAPI-backend-122660?style=flat-square) ![SQLite storage](https://img.shields.io/badge/SQLite-storage-122660?style=flat-square)

# InternHub AI · Career Companion

[![Account tests](https://github.com/Reshinth342/ai-career-companion/actions/workflows/auth.yml/badge.svg)](https://github.com/Reshinth342/ai-career-companion/actions/workflows/auth.yml)

Explore sample internships, match skills to openings and plan what to learn next. This project combines a browser dashboard with a FastAPI backend, SQLite and a hybrid recommendation engine. The seeded listings are examples, not verified vacancies.

**[Watch the walkthrough](docs/demo.gif) · [Windows setup](#try-it-on-windows) · [Full screenshot](docs/preview.jpg)**

## Walkthrough

Switch between Frontend, Data and Backend to see how a sample profile compares. After sign-in, filter the dashboard chart by internships or courses to compare your strongest matches.

![Animated walkthrough of AI Career Companion](docs/demo.gif)

<details>
<summary>Desktop screenshot</summary>

![Desktop view of AI Career Companion](docs/preview.jpg)

</details>

## How it fits together

```mermaid
flowchart LR
  A[Student dashboard] --> B[FastAPI]
  B <--> C[(SQLite)]
  B --> D[Recommendation engine] --> A
```

## Try it on Windows

1. Install Python 3.11. [Download the source](https://github.com/Reshinth342/ai-career-companion/archive/refs/heads/main.zip) and extract it.
2. Double-click **start.bat**. It creates a virtual environment inside the backend folder and installs dependencies.
3. Visit [the local dashboard](http://localhost:8000/) and create a student account. Use a sample profile for testing.
4. Add skills and explore recommendations. The [API reference](http://localhost:8000/docs) is available while the server runs.

## Manual setup

From the repository root, use a Python 3.11 virtual environment.

```sh
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## Accounts and upgrades

- Login verifies the supplied password. Registration creates students only. Use 12 or more characters within 72 UTF-8 bytes.
- No default administrator is provisioned. To create a new administrator, run `python create_admin.py` from the backend folder with the virtual environment active. The tool never promotes an existing account.
- The previous public demo admin identity is retired. Back up existing data, review existing accounts and administrative access, and invalidate earlier sessions before reconnecting an existing deployment. Review previous access to any uploaded files.
- Set **INTERNHUB_JWT_SECRET** to a new private, randomly generated secret of at least 32 characters for persistent deployments. The local fallback changes at restart. Use the same private secret for all workers. Never commit it.
- Google sign-in is optional. Configure GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET and GOOGLE_REDIRECT_URI on the server. The default callback is `http://localhost:8000/api/auth/google/callback`.

## Project map

| Area | Purpose |
| --- | --- |
| frontend | HTML, CSS, API client, authentication and dashboards |
| backend/routes | Profiles, internships, applications, recommendations and admin APIs |
| backend/ai | Sample data, recommendation logic and résumé analysis |
| backend/test_auth.py | Isolated account and seed-data regression tests |

## Tests and deployment

From the backend directory, install pytest and run `python -m pytest -q test_auth.py`. Tests use an in-memory database. See the [account workflow](https://github.com/Reshinth342/ai-career-companion/actions/workflows/auth.yml) for the startup check.

This repository targets local development. SQLite and uploads need persistent storage. Keep databases, personal résumés and access tokens out of version control. Review storage, authentication, privacy and hosting requirements before collecting real applicant data. This update does not migrate a deployed database.

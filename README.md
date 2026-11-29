# Jobby — Job Application Tracker

A full-stack web app to track your job applications, built with FastAPI and PostgreSQL.

---

## Features

- Add, edit, and delete job applications
- Track status: Applied, Interviewing, Offered, Rejected
- Filter applications by status
- AI-powered job description parser:  paste a JD and extract fields automatically
- Detail view for each application (requirements, tech stack, salary, notes, benefits)

---

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, PostgreSQL
- **Frontend:** Jinja2 templates, vanilla JavaScript
- **AI:** Claude CLI via subprocess
- **Testing:** pytest, FastAPI TestClient
- **Deployment:** Docker, Docker Compose

---

## Running the App

**Prerequisites:** Docker

```bash
git clone <your-repo-url>
cd final_project_jobby
docker compose up --build
```

Then open: [http://localhost:8000/ui](http://localhost:8000/ui)


---

## Project Structure

```
app/
├── main.py               # FastAPI entry point
├── models/               # Pydantic models
├── repository/           # Database connection and SQLAlchemy schemas
├── routes/               # API endpoints
├── services/             # AI JD parser
└── templates/            # HTML UI

tests/
├── conftest.py           # Test fixtures and DB setup
├── test_applications.py  # Integration tests
└── test_jd_parser.py     # Unit tests
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/applications` | Get all applications |
| GET | `/applications/{id}` | Get one application |
| POST | `/applications` | Create an application |
| PUT | `/applications/{id}` | Update an application |
| DELETE | `/applications/{id}` | Delete an application |
| POST | `/applications/parse-jd` | Parse a job description with AI |
| GET | `/ui` | Web interface |

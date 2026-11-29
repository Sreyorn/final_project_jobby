# Jobby — Job Application Tracker

A web app to track job applications, built with FastAPI and PostgreSQL. Users can manually enter the details of a job description or  put in just the raw job description and parse it using Claude code via subprocess in the terminal. AI will turn this raw JD into a nicely formatted job application. 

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

> **Note:** The AI job description parser uses the Claude CLI via subprocess and requires the Claude CLI to be installed and logged in on the host machine. This feature does not work when running via Docker. All other features (CRUD, filtering, detail view) work fully in Docker.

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



## AI Assistance

Parts of this project were assisted by Claude in the following areas:
- Frontend UI (`app/templates/index.html`) — layout, styling, and JavaScript were generated with AI assistance
- Backend concepts — SQLAlchemy sessions and Docker were explained and taught through AI
- Debugging — errors such as enum serialization, route ordering, and Docker timing issues were diagnosed with AI assistance


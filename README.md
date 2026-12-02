# Rule-Based Diagnosis System

A database-driven symptom assessment prototype built with Python, Flask, React and SQLite.

## Overview

The Rule-Based Diagnosis System is an academic software development project exploring how predefined medical knowledge, weighted symptom associations and symptom synonyms can be used to generate preliminary symptom-matching results.

The project also includes an administrative interface intended to allow authorized professionals to manage the underlying disease and symptom information without directly modifying the database.

The system explores the integration of frontend development, backend application logic, relational database management and rule-based reasoning.

**Important:** This is an educational prototype, not a clinically validated diagnostic tool. It must not be used to diagnose conditions, make treatment decisions or replace professional medical consultation.

## Key Features

### Administrative Dashboard
- React-based administrative dashboard.
- Navigation between disease, symptom and rule management sections.
- Separate interfaces for managing diseases and symptoms.

### Disease Management
- Retrieve existing diseases from the database.
- Add new diseases.
- Delete existing diseases.
- Check for duplicate disease entries.

### Symptom Management
- Retrieve existing symptoms.
- Add new symptoms.
- Delete existing symptoms.
- Basic input validation and duplicate checking.

### Rule-Based Matching Engine
- Retrieve disease-symptom associations from the database.
- Associate symptoms with predefined weights.
- Calculate symptom-matching percentages.
- Identify the highest-scoring matching conditions.
- Support symptom synonyms to accommodate variations in user input.

*The diagnosis engine currently exists as a Python service but has not yet been exposed through a dedicated Flask API endpoint.*

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, JavaScript, CSS |
| Backend | Python, Flask |
| API | REST API, JSON |
| Database | SQLite |
| Cross-origin requests | Flask-CORS |
| Frontend development | Create React App |
| Version control | Git and GitHub |

## Project Structure

```text
rulebased/
│
├── admin-frontend/
│   ├── public/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.js
│   │   │   ├── disease.js
│   │   │   ├── Symptoms.js
│   │   │   └── Rules.js
│   │   ├── App.js
│   │   ├── App.css
│   │   └── Dashboard.css
│   └── package.json
│
├── database/
│   └── connection.py
│
├── routes/
│   ├── diseases.py
│   ├── symptoms.py
│   └── rules.py
│
├── services/
│   ├── diagnosis_engine.py
│   └── knowledge_bulider.py
│
├── database_setup.py
├── database_tables.db
├── app.py
├── requirements.txt
└── .gitignore
```

## Application Architecture

The project follows a frontend-backend-database architecture.

1. **Frontend:** React provides the administrative interface through which users interact with disease and symptom records.
2. **Backend:** Flask exposes API endpoints that process frontend requests and communicate with the database.
3. **Database:** SQLite stores disease records, symptoms, their associations, weights and synonym relationships.
4. **Service layer:** Python services retrieve database records, construct the knowledge base and perform weighted symptom matching.

## API Endpoints

The Flask backend currently exposes the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/diseases` | Retrieve diseases |
| POST | `/diseases` | Add a disease |
| DELETE | `/diseases/<id>` | Delete a disease |
| GET | `/symptoms` | Retrieve symptoms |
| POST | `/symptoms` | Add a symptom |
| DELETE | `/symptoms/<id>` | Delete a symptom |
| GET | `/rules` | Retrieve disease-symptom associations |

The API uses JSON for request and response data.

## Getting Started

### Prerequisites

- Python 3.9 or later.
- Node.js and npm.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/Brad-Ondieki/rulebased.git

cd rulebased
```

### 2. Set up the Python backend

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
pip install flask-cors
```

*Flask-CORS is currently imported by the application but is not yet listed in requirements.txt. The separate installation command is a temporary workaround.*

### 3. Start the Flask backend

From the project root directory:

```bash
python app.py
```

The backend runs at:

```text
http://127.0.0.1:5000
```

The application currently expects the existing `database_tables.db` file to be available in the project root.

### 4. Set up the React frontend

Open another terminal:

```bash
cd admin-frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm start
```

The React application will be available at:

```text
http://localhost:3000
```

Ensure the Flask backend is running before interacting with the administrative interface.

## Current Development Status

The project is under active development.

Implemented:
- Flask application initialization.
- Database connection layer.
- Disease and symptom API endpoints.
- React administrative dashboard.
- Disease and symptom management interfaces.
- Weighted symptom-matching service.
- Database-backed knowledge-base construction.

In progress:
- Rules management interface.
- Synonym administration.
- Integration of the diagnosis engine with a dedicated API endpoint.
- Improved application validation and error handling.
- Frontend and backend testing.
- Authentication and access control.
- Database initialization and setup improvements.

## Limitations and Considerations

- The application is an academic prototype and has not undergone clinical validation.
- The current administrative endpoints do not implement authentication or authorization.
- The diagnosis engine is not yet connected to a public-facing diagnosis interface.
- The current frontend and backend are designed for local development.
- Database initialization and dependency configuration require further refinement before fresh installations can be considered reproducible.

## Future Improvements

- Complete the administrative rules and synonym management interfaces.
- Expose the diagnosis engine through a dedicated API.
- Improve frontend responsiveness and accessibility.
- Implement authentication and role-based access control.
- Expand automated testing.
- Improve database initialization and migration procedures.
- Introduce deployment configuration and production security practices.

## Author

**Bradley Noel Ondieki**

GitHub: [Brad-Ondieki](https://github.com/Brad-Ondieki)

Repository: [Rule-Based Diagnosis System](https://github.com/Brad-Ondieki/rulebased)

---

*Developed as an academic software development project exploring rule-based reasoning, web application development and database integration.*

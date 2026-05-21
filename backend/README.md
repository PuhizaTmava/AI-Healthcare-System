# AI Healthcare Appointment System

## Project Overview

AI Healthcare Appointment System is a client-server web application that allows patients to book medical appointments, doctors to manage appointments, and admins to manage system data.

The system includes authentication, role-based authorization, RESTful APIs, database models, AI chatbot integration with OpenAI API, background tasks, caching logic, and multi-tenancy support.

## Technologies Used

### Backend
- FastAPI
- SQLAlchemy ORM
- SQLite
- JWT Authentication
- OpenAI API
- Redis Caching
- Background Tasks

### Frontend
- React
- TypeScript
- Context API
- Vite

## Main Features

- User registration and login
- JWT authentication
- Role-based authorization
- Doctor management
- Appointment management
- AI symptom checker
- OpenAI chatbot endpoint
- Search and filtering
- Logging middleware
- Background email notification task
- Redis caching implementation
- Multi-tenancy structure
- Swagger API documentation

## Project Structure

```bash
AI-Healthcare-System/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── database/
│   └── healthcare.db
│
├── frontend/
│   ├── src/
│   │   ├── context/
│   │   └── App.tsx
│   └── package.json
│
└── README.md


BACKEND SETUP

cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload


Swagger UI
http://127.0.0.1:8000/docs

FRONTEND SETUP

cd frontend
npm install
npm run dev

http://localhost:5173


## CI/CD

The project includes a GitHub Actions workflow that runs backend tests automatically on push and pull requests to the main branch.
# Placement Portal Application

A full-stack placement management system for colleges and recruiters. The platform connects students, companies, and administrators in one workflow for managing placement drives, applications, and placement analytics.

## Overview

This project includes:

- A Flask backend that exposes REST APIs for authentication, user management, drives, applications, and statistics
- A Vue 3 frontend for student, company, and admin dashboards
- Role-based access for students, companies, and administrators

## Key Features

- User registration and login
- Role-based access control
- Student profile management
- Company profile management
- Placement drive creation and management
- Job application submission and tracking
- Application approval and rejection workflow
- Placement statistics dashboard

## Tech Stack

### Backend
- Python 3.10+
- Flask
- Flask-RESTful
- Flask-SQLAlchemy
- Flask-Security-Too
- SQLite

### Frontend
- Vue 3
- Vite
- Pinia
- Vue Router
- Chart.js

## Project Structure

- backend/ - Flask API and database models
- frontend/ - Vue frontend application
- backend/api.yaml - API specification

## Getting Started

### 1. Backend Setup

```bash
cd backend
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend:

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

### 2. Frontend Setup

Open a second terminal and run:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

## Default Credentials

When the application starts for the first time, an admin account is created automatically:

```text
Username: admin
Password: admin
```

## API Documentation

The API contract is available in:

```text
backend/api.yaml
```

## Deployment Notes

For a production deployment, consider the following:

- Replace SQLite with a managed database such as PostgreSQL or MySQL
- Configure environment variables for secrets and configuration
- Set up a proper reverse proxy and HTTPS certificate
- Build the frontend for production:

```bash
cd frontend
npm run build
```

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes and test them locally
4. Submit a pull request with a clear description

## Notes

- The backend uses SQLite by default for local development.
- The app is designed for development and demonstration purposes and can be extended for production deployment.

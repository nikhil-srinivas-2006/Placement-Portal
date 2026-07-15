# Placement Portal

## Overview

The Placement Portal is a web-based application that connects students, companies, and administrators on a single platform for campus recruitment.

The application supports three user roles:

* **Administrator**

  * Manage registered users
  * Approve company registrations
  * View placement statistics
  * Monitor placement drives

* **Company**

  * Create and manage company profile
  * Create placement drives
  * View applicants
  * Accept or reject applications

* **Student**

  * Create and update profile
  * Browse placement drives
  * Apply for jobs
  * Track application status
  * Withdraw applications

---

## Technology Stack

### Backend

* Python
* Flask
* Flask-RESTful
* Flask-SQLAlchemy
* Flask-Security-Too
* SQLite

### Frontend

* Vue.js
* Bootstrap 5
* JavaScript

### Other Libraries

* Chart.js
* Fetch API

---

# Installation

## Prerequisites

Install the following software before running the project:

* Python 3.10+
* Node.js (v18 or above recommended)
* npm

---

# Backend Setup

Navigate to the backend directory.

```bash
cd backend
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Run the Flask application.

```bash
python app.py
```

The backend server starts at

```
http://127.0.0.1:5000
```

---

# Frontend Setup

Open another terminal.

Navigate to the frontend directory.

```bash
cd frontend
```

Install all dependencies.

```bash
npm install
```

Start the Vue development server.

```bash
npm run dev
```

The frontend runs at

```
http://localhost:5173
```

---

# Default Administrator Account

An administrator account is automatically created when the application is run for the first time.

Default credentials:

```
Username: admin
Password: admin
```

(Change these if you have configured different credentials.)

---

# API Documentation

The REST API specification is available in:

```
api.yaml
```

---

# Features

* User Authentication
* Role-Based Authorization
* Student Profile Management
* Company Profile Management
* Company Approval by Administrator
* Placement Drive Management
* Job Applications
* Application Status Tracking
* Accept/Reject Applications
* Placement Statistics Dashboard

---

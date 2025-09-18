Clinic Management System — Documentation
1. Overview

This project is a small-scale Clinic Management System built for learning Flask with database integration. It allows staff to register patients and schedule appointments.

2. System Requirements

Python 3.9+

pip (Python package manager)

Virtualenv (recommended)

if you use pycharm pro version make a project for a flask app

3. Database Models
Patient

id (Integer, PK)

name (String, required)

age (Integer)

phone (String)

notes (Text)

created_at (Datetime, auto)

appointments (Relationship → Appointment)

Appointment

id (Integer, PK)

patient_id (ForeignKey → Patient.id)

date (Datetime, required)

reason (String)

created_at (Datetime, auto)

4. Routes
Route	Method	Description

/	GET	Home page
/patients	GET	List all patients

/patients/add	GET/POST	Add new patient

/patients/<id>	GET	View patient details

/patients/<id>/delete	GET	Delete patient

/appointments	GET	List appointments

/appointments/add	GET/POST	Schedule new appointment

5. Frontend

Uses Bootstrap 5 for responsive design

Includes custom CSS animations

JavaScript enhances UI interactivity

6. Deployment Notes

Replace SQLite with PostgreSQL/MySQL for production

Use environment variables for SECRET_KEY & DB_URI

Deploy with Gunicorn/uWSGI + Nginx
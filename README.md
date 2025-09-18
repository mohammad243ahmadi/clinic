Flask Clinic (SQLite)

A simple Clinic Management System built using Flask (Python) and SQLite. It allows staff to manage patients and appointments through a clean web interface with Bootstrap styling and animations.

🚀 Features

Add, view, search, and delete patients

Schedule and manage appointments

SQLite database with SQLAlchemy ORM

Responsive frontend with Bootstrap 5

Smooth animations using custom CSS + JavaScript

📂 Project Structure

flask-clinic/


├── app.py                # Main Flask app

├── data.py                # run for making database

├── requirements.txt      # Dependencies

├── README.md             # Project overview and setup

├── DOCUMENTATION.md      # Technical documentation

├── static/

│   ├── css/

│   │   └── styles.css    # Custom styling

│   └── js/

│       └── main.js       # Custom animations

└── templates/

    ├── base.html
    ├── index.html
    ├── patients.html
    ├── add_patient.html
    ├── view_patient.html
    ├── appointments.html
    └── add_appointment.html
⚙️ Installation
1. Clone the repository
git clone https://github.com/mohammad243ahmadi/clinic.git
cd flask-clinic
2. Create a virtual environment (recommended)

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Initialize the database

simplay run the data.py file 

5. Run the server
flask run

Visit 👉 https://clinic-vrev.onrender.com/  or for local test
http://127.0.0.1:5000

🛠️ Tech Stack

Flask (Python Web Framework)

SQLite (Lightweight Database)

SQLAlchemy (ORM)

Bootstrap 5 (Frontend styling)

JavaScript + CSS (Animations & UI effects)

📌 Notes

Default SQLite DB file: clinic.db

Update SECRET_KEY in app.py for production

For deployment, consider using Gunicorn / uWSGI + Nginx
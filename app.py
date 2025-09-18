
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinic.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-secret-change-this'

db = SQLAlchemy(app)

# Models
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    age = db.Column(db.Integer)
    phone = db.Column(db.String(50))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    appointments = db.relationship('Appointment', backref='patient', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Patient {self.id} {self.name}>'

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    reason = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Appointment {self.id} {self.date}>'

# Routes
@app.route('/')
def index():
    patient_count = Patient.query.count()
    upcoming = Appointment.query.filter(Appointment.date >= datetime.utcnow()).order_by(Appointment.date).limit(5).all()
    return render_template('index.html', patient_count=patient_count, upcoming=upcoming)

@app.route('/patients')
def patients():
    q = request.args.get('q', '')
    if q:
        people = Patient.query.filter(Patient.name.contains(q)).order_by(Patient.created_at.desc()).all()
    else:
        people = Patient.query.order_by(Patient.created_at.desc()).all()
    return render_template('patients.html', patients=people, q=q)

@app.route('/patients/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age') or None
        phone = request.form.get('phone')
        notes = request.form.get('notes')
        if not name:
            flash('Name is required.', 'danger')
            return redirect(url_for('add_patient'))
        patient = Patient(name=name, age=int(age) if age else None, phone=phone, notes=notes)
        db.session.add(patient)
        db.session.commit()
        flash('Patient added.', 'success')
        return redirect(url_for('patients'))
    return render_template('add_patient.html')

@app.route('/patients/<int:patient_id>')
def view_patient(patient_id):
    p = Patient.query.get_or_404(patient_id)
    return render_template('view_patient.html', patient=p)

@app.route('/patients/<int:patient_id>/delete', methods=['POST'])
def delete_patient(patient_id):
    p = Patient.query.get_or_404(patient_id)
    db.session.delete(p)
    db.session.commit()
    flash('Patient deleted.', 'info')
    return redirect(url_for('patients'))

@app.route('/appointments')
def appointments():
    appts = Appointment.query.order_by(Appointment.date).all()
    return render_template('appointments.html', appointments=appts)

@app.route('/appointments/add', methods=['GET', 'POST'])
def add_appointment():
    patients_list = Patient.query.order_by(Patient.name).all()
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        date_str = request.form.get('date')
        reason = request.form.get('reason')
        if not (patient_id and date_str):
            flash('Patient and date are required.', 'danger')
            return redirect(url_for('add_appointment'))
        try:
            date = datetime.fromisoformat(date_str)
        except Exception as e:
            flash('Invalid date format.', 'danger')
            return redirect(url_for('add_appointment'))
        appt = Appointment(patient_id=int(patient_id), date=date, reason=reason)
        db.session.add(appt)
        db.session.commit()
        flash('Appointment scheduled.', 'success')
        return redirect(url_for('appointments'))
    return render_template('add_appointment.html', patients=patients_list)

if __name__ == '__main__':
    app.run(debug=True)
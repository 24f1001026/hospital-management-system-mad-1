from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import json

db = SQLAlchemy()

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    mobile = db.Column(db.String(15), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='admin')
    
    # One Admin can create many Doctors
    doctors = db.relationship('Doctor', backref='created_by', lazy=True)
    department = db.relationship('Department', backref='managed_by', lazy=True)

class Doctor(db.Model):
    id = db.Column(db.Integer , primary_key=True)
    username = db.Column(db.String(50) , unique=True , nullable=False)
    email = db.Column(db.String(100) , unique=True , nullable=False) 
    mobile = db.Column(db.String(15) , unique=True , nullable=False)
    password = db.Column(db.String(100) , nullable=False)

    # For storing department as A string
    department = db.Column(db.String(100) , nullable=True)

    # For Storing availability as A string
    availability = db.Column(db.String(500) , nullable=True)
 
    # For storing status ("Active", "blocked")
    status = db.Column(db.String(20) , nullable=False , default='active')
    role = db.Column(db.String(50) , nullable=False , default='doctor')
    
    # For Tracking which admin created The doctor
    created_by_admin_id = db.Column(db.Integer , db.ForeignKey('admin.id') , nullable=True)

    appointments = db.relationship('Appointment', backref='doctor', lazy=True)
    treatments = db.relationship('Treatment', backref='doctor', lazy=True)

    def get_availability(self):
        if self.availability:
            return json.loads(self.availability)
        return []

    def set_availability(self, avail_list):
        self.availability = json.dumps(avail_list)


class Patient(db.Model):
    id = db.Column(db.Integer , primary_key=True)
    username = db.Column(db.String(50) , unique=True , nullable=False)
    email = db.Column(db.String(100) , unique=True , nullable=True) 
    mobile = db.Column(db.String(15) , unique=True , nullable=False)
    password = db.Column(db.String(100) , nullable=False)

    # For storing status of patient as String ("active", "blocked")
    status = db.Column(db.String(20) , nullable=False , default='active')
    # For storing role Of User 
    role = db.Column(db.String(50) , nullable=False , default='patient')

    # One Patient can have many Appointments   1-to-Many
    appointment = db.relationship('Appointment', backref='patient', lazy=True)
    treatments = db.relationship('Treatment', backref='patient', lazy=True)

class Appointment(db.Model):
    appointment_id = db.Column(db.Integer , primary_key=True)
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.id') , nullable=False)
    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.id') , nullable=False)
    appointment_date = db.Column(db.Date , nullable=False)
    appointment_time = db.Column(db.Time , nullable=False)
    reason_for_visit = db.Column(db.String(500) , nullable=True)

    # For Storing sAatus ("Booked", "Completed", "Cancelled")
    appointment_status = db.Column(db.String(20) , nullable=False , default='Booked')
    treatment = db.relationship('Treatment', backref='appointment', uselist=False)


class Treatment(db.Model):
    treatment_id = db.Column(db.Integer , primary_key=True)
    appointment_id = db.Column(db.Integer , db.ForeignKey('appointment.appointment_id') , nullable=False)
    diagnosis = db.Column(db.String(500) , nullable=False)
    prescription = db.Column(db.String(500) , nullable=False)
    treatment_date = db.Column(db.Date , nullable=False)
    follow_up_date = db.Column(db.Date , nullable=True)
    notes = db.Column(db.String(1000) , nullable=True)

    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.id') , nullable=False)
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.id') , nullable=False)


class Department(db.Model):
    department_id = db.Column(db.Integer , primary_key=True)
    department_name = db.Column(db.String(100) , unique=True , nullable=False)
    department_description = db.Column(db.String(500) , nullable=False)
    created_by_admin_id = db.Column(db.Integer , db.ForeignKey('admin.id') , nullable=True)

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Admin(db.Model):
    admin_id = db.Column(db.Integer , primary_key=True)
    admin_email = db.Column(db.String(100) , unique=True , nullable=False) 
    admin_mobile = db.Column(db.String(15) , unique=True , nullable=False)
    admin_password = db.Column(db.String(100) , nullable=False)

class Doctor(db.Model):
    doctor_id = db.Column(db.Integer , primary_key=True)
    doctor_email = db.Column(db.String(100) , unique=True , nullable=False) 
    doctor_mobile = db.Column(db.String(15) , unique=True , nullable=False)
    doctor_password = db.Column(db.String(100) , nullable=False)

class Patient(db.Model):
    patient_id = db.Column(db.Integer , primary_key=True)
    patient_email = db.Column(db.String(100) , unique=True , nullable=True) 
    patient_mobile = db.Column(db.String(15) , unique=True , nullable=False)
    patient_Aadhar = db.Column(db.String(12) , unique=True , nullable=False)
    patient_password = db.Column(db.String(100) , nullable=False)

class Appointment(db.Model):
    appointment_id = db.Column(db.Integer , primary_key=True)
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.patient_id') , nullable=False)
    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.doctor_id') , nullable=False)
    appointment_date = db.Column(db.Date , nullable=False)
    appointment_time = db.Column(db.Time , nullable=False)


class treatment(db.Model):
    treatment_id = db.Column(db.Integer , primary_key=True)
    appointment_id = db.Column(db.Integer , db.ForeignKey('appointment.appointment_id') , nullable=False)
    diagnosis = db.Column(db.String(500) , nullable=False)
    prescription = db.Column(db.String(500) , nullable=False)
    treatment_date = db.Column(db.Date , nullable=False)

class department(db.Model):
    department_id = db.Column(db.Integer , primary_key=True)
    department_name = db.Column(db.String(100) , unique=True , nullable=False)
    department_description = db.Column(db.String(500) , nullable=False)




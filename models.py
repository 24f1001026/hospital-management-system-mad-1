from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Admin(db.Model):
    admin_id = db.Column(db.Integer, primary_key=True)
    admin_username = db.Column(db.String(50), unique=True, nullable=False)
    admin_email = db.Column(db.String(100), unique=True, nullable=False)
    admin_mobile = db.Column(db.String(15), unique=True, nullable=False)
    admin_password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='admin')
    
    # One Admin can create many Doctors
    doctors = db.relationship('Doctor', backref='created_by', lazy=True)
    department = db.relationship('Department', backref='managed_by', lazy=True)

class Doctor(db.Model):
    doctor_id = db.Column(db.Integer , primary_key=True)
    doctor_username = db.Column(db.String(50) , unique=True , nullable=False)
    doctor_email = db.Column(db.String(100) , unique=True , nullable=False) 
    doctor_mobile = db.Column(db.String(15) , unique=True , nullable=False)
    doctor_password = db.Column(db.String(100) , nullable=False)

    # For storing specialization as A string
    doctor_specialization = db.Column(db.String(100) , nullable=False)

    # For Storing availability as A string (e.g., "Mon-Fri 9am-5pm")
    doctor_availability = db.Column(db.String(100) , nullable=False)
 
    # For storing status ("active", "inactive" , "on leave" , "blocked")
    doctor_status = db.Column(db.String(20) , nullable=False , default='active')
    role = db.Column(db.String(50) , nullable=False , default='doctor')

    # For Tracking which admin created The doctor
    created_by_admin_id = db.Column(db.Integer , db.ForeignKey('admin.admin_id') , nullable=False)

    # which department this doctor belongs to
    doctor_department_id = db.Column(db.Integer, db.ForeignKey('department.department_id'), nullable=True)

    # One Doctor can have many Appointments   1-to-Many
    appointment = db.relationship('Appointment', backref='doctor', lazy=True)    

    # One Doctor can have many Treatments   1-to-Many
    treatment = db.relationship('Treatment', backref='doctor', lazy=True)


class Patient(db.Model):
    patient_id = db.Column(db.Integer , primary_key=True)
    patient_username = db.Column(db.String(50) , unique=True , nullable=False)
    patient_email = db.Column(db.String(100) , unique=True , nullable=True) 
    patient_mobile = db.Column(db.String(15) , unique=True , nullable=False)
    patient_password = db.Column(db.String(100) , nullable=False)

    # For storing status of patient as String ("active", "inactive" , "blocked")
    patient_status = db.Column(db.String(20) , nullable=False , default='active')
    # For storing role Of User 
    role = db.Column(db.String(50) , nullable=False , default='patient')


    # For linking patient to their treatment records  (1-1 relationship)
    patient_treatment_id = db.Column(db.Integer, db.ForeignKey('treatment.treatment_id'), nullable=True)


    # One Patient can have many Appointments   1-to-Many
    appointment = db.relationship('Appointment', backref='patient', lazy=True)


class Appointment(db.Model):
    appointment_id = db.Column(db.Integer , primary_key=True)
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.patient_id') , nullable=False)
    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.doctor_id') , nullable=False)
    appointment_date = db.Column(db.Date , nullable=False)
    appointment_time = db.Column(db.Time , nullable=False)
    reason_for_visit = db.Column(db.String(500) , nullable=True)

    # For Storing sAatus ("Booked", "Completed", "Cancelled")
    appointment_status = db.Column(db.String(20) , nullable=False , default='Booked')


class Treatment(db.Model):
    treatment_id = db.Column(db.Integer , primary_key=True)
    appointment_id = db.Column(db.Integer , db.ForeignKey('appointment.appointment_id') , nullable=False)
    diagnosis = db.Column(db.String(500) , nullable=False)
    prescription = db.Column(db.String(500) , nullable=False)
    treatment_date = db.Column(db.Date , nullable=False)
    follow_up_date = db.Column(db.Date , nullable=True)
    notes = db.Column(db.String(1000) , nullable=True)

    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.doctor_id') , nullable=False)
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.patient_id') , nullable=False)



class Department(db.Model):
    department_id = db.Column(db.Integer , primary_key=True)
    department_name = db.Column(db.String(100) , unique=True , nullable=False)
    department_description = db.Column(db.String(500) , nullable=False)
    doctors_in_department = db.relationship('Doctor', backref='department', lazy=True)
    managed_by_admin_id = db.Column(db.Integer , db.ForeignKey('admin.admin_id') , nullable=False)






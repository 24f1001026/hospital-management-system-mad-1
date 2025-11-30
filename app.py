from flask import Flask , render_template , request , url_for , redirect , flash , session 
from models import db , Admin , Doctor , Patient , Appointment , Treatment , Department
from werkzeug.security import generate_password_hash , check_password_hash
from datetime import datetime, timedelta
from sqlalchemy import func
import json


app = Flask(__name__)

app.config['SECRET_KEY'] = 'Ayush3026#'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///HMS.db'

db.init_app(app)

# defining admin credentials
def initialising_admin():
    with app.app_context():
        db.create_all()  # Ensures all tables are created

        existing_admin = Admin.query.filter_by(username='Ayush30').first()
        if not existing_admin:
            hashed_password = generate_password_hash('admin123' , method='pbkdf2:sha256')
            admin = Admin(username='Ayush30', email='Ayush@example.com',mobile='1234567890', password=hashed_password)
            db.session.add(admin)
            db.session.commit()

# Add these methods
def get_availability(self):
    if self.availability:
        return json.loads(self.availability)
    return []

def set_availability(self, avail_list):
    self.availability = json.dumps(avail_list)

@app.route("/")
def home():
    return render_template("home.html")


# Registration Route
@app.route("/registration" , methods = ['GET' , 'POST'])
def registration():
    if request.method == 'POST':
        username = request.form['username']
        mobile = request.form['mobile']
        email = request.form['email']
        password = request.form['password']

        # hash the patient_password here for security 
        hashed_password = generate_password_hash(password , method = 'pbkdf2:sha256')


        # For Checking if the patient_username already exists or not 
        existing_user = Patient.query.filter((Patient.username == username) | (Patient.email == email)).first()
        if existing_user:
            flash("Username or Email already exists! Please choose a different username or email.","warning")
            return redirect(url_for('registration'))

        # Create a new Patient instance and add it to the database
        new_patient = Patient(username=username, mobile=mobile, email=email, password=hashed_password)

        db.session.add(new_patient)
        db.session.commit()
        flash("Registration Successful! Please Login to Continue." ,"success")
        return redirect(url_for('login'))
    return render_template("registration.html")


# Login Route
@app.route("/login" , methods = ['GET' , 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        username = request.form['username']
        password = request.form['password']
        user = None
        
        # defining user as role
        if role == 'admin':
            user = Admin.query.filter_by(username=username).first()
        elif role == 'doctor':
            user = Doctor.query.filter_by(username=username).first()
        elif role == 'patient':
            user = Patient.query.filter_by(username=username).first()

        # Check Password and login user
        if user :
            if check_password_hash(user.password , password):
                # Check if doctors or patient is blocked 
                if (role == "doctor" or role == "patient") and user.status == 'blocked':
                    flash("Your account has been blocked by admin. Please contact support.","danger")
                    return redirect(url_for('login'))
                
                # Storing login sessions information
                session['user_id'] = user.id
                session['role'] = role
                flash(f"Login Successful! You logged in as {role}" ,"success")

                # redirect to dhashborad of respective role
                if role == "admin":
                    return redirect(url_for("admin_dashboard"))
                if role == "doctor":
                    return redirect(url_for("doctor_dashboard", doctor_id=user.id))
                if role == "patient":
                    return redirect(url_for("patient_dashboard", patient_id=user.id))  
                
            else:
                flash("Invalid Password! Please try again.","danger")
        
        else:
            flash(f"No {role} found with that username. Please try again.","danger")
    
    return render_template("login.html")


# search route for Admin
@app.route("/admin_search", methods=["GET", "POST"])
def admin_search():
    doctors = []
    patients = []

    if request.method == "POST":
        search_query = request.form.get("search", "").strip()
        if search_query:
            # Search doctors by name
            doctors = Doctor.query.filter(Doctor.username.ilike(f"%{search_query}%")).all()
            # Search patients by name
            patients = Patient.query.filter(Patient.username.ilike(f"%{search_query}%")).all()

    return render_template("admin_search.html", doctors=doctors, patients=patients)

# Admin Dashboard route
@app.route("/admin_dashboard")
def admin_dashboard():
    departments = Department.query.all()
    doctors = Doctor.query.all()
    patients = Patient.query.all()

    total_doctors = Doctor.query.count()
    total_patients = Patient.query.count()
    total_departments = Department.query.count()
    total_appointments = Appointment.query.count()  
    appointments = Appointment.query.order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()

    return render_template("admin_dashboard.html" , departments = departments , doctors=doctors, patients = patients ,total_doctors=total_doctors,total_patients=total_patients,total_departments=total_departments,total_appointments=total_appointments , appointments=appointments)

# Create Department route
@app.route("/create_department", methods=['GET', 'POST'])
def create_department():
    if request.method == 'POST':
        department_name = request.form['department_name']
        department_description = request.form['department_description']

        # Creating new department instance and adding it to the database
        new_department = Department(department_name=department_name,department_description=department_description,created_by_admin_id=session.get('user_id'))  # assuming session stores admin ID
        db.session.add(new_department)
        db.session.commit()

        flash(f"Department {department_name} Created Successfully!", "success")
        return redirect(url_for('admin_dashboard'))
        
    return render_template("create_department.html")

# Edit Department route
@app.route("/edit_department/<int:department_id>", methods=['GET', 'POST'])
def edit_department(department_id):
    department = Department.query.get_or_404(department_id)

    if request.method == 'POST':
        department.department_name = request.form['department_name']
        department.department_description = request.form['department_description']

        db.session.commit()
        flash(f"Department {department.department_name} details updated successfully!", "primary")
        return redirect(url_for('admin_dashboard'))

    return render_template("edit_department.html", department=department)

# Delete Department route
@app.route("/delete_department/<int:department_id>", methods=['GET', 'POST'])
def delete_department(department_id):
    department = Department.query.get_or_404(department_id)
    db.session.delete(department)
    db.session.commit()
    flash(f"Department {department.department_name} deleted successfully!", "danger")
    return redirect(url_for('admin_dashboard'))


# Create Doctor route
@app.route("/create_doctor" , methods = ['GET' , 'POST'])
def create_doctor():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash("You must be logged in as an admin to perform this action!", "danger")
        return redirect(url_for('login'))
    
    departments = Department.query.all()                                 #for Feching all departments for dropdown selection
    
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        mobile = request.form['mobile']
        password = request.form['password']
        department = request.form['department']

        # hash the doctor_password here for security
        hashed_password = generate_password_hash(password , method = 'pbkdf2:sha256')
 
        # For Checking if the doctor_username already exists or not
        existing_doctor = Doctor.query.filter((Doctor.username == username) | (Doctor.email == email)).first()
        if existing_doctor:
            flash(" Username or Email already exists! Please choose a different username or email." , "danger")
            return redirect(url_for('create_doctor'))
         
        # Creating new doctors instance and adding it to the database
        new_doctor = Doctor(username=username, email=email, mobile=mobile, password=hashed_password, department=department, created_by_admin_id=session.get('user_id'))
        db.session.add(new_doctor)
        db.session.commit()

        flash(f"Doctor {username} Created Successfully!" , "success")
        return redirect(url_for('admin_dashboard'))
    
    return render_template("create_doctor.html",departments=departments)

# Edit Doctor route
@app.route("/edit_doctor/<int:doctor_id>" , methods = ['GET' , 'POST'])
def edit_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    departments = Department.query.all()  # Fetch all departments

    if request.method == 'POST':
        doctor.username = request.form['username']
        doctor.email = request.form['email']
        doctor.mobile = request.form['mobile']
        doctor.password = generate_password_hash(request.form['password'] , method = 'pbkdf2:sha256')
        doctor.department = request.form['department']

        db.session.commit()
        flash(f"Doctor {doctor.username} details updated successfully!" , "success")
        return redirect(url_for('admin_dashboard'))

    return render_template("edit_doctor.html", doctor=doctor , departments=departments)


# Change Doctor Status route (block/unblock)
@app.route('/change_doctor_status/<int:doctor_id>', methods=['GET','POST'])
def change_doctor_status(doctor_id):
    doctors = Doctor.query.get_or_404(doctor_id)
    if doctors.status == 'active':
        doctors.status = 'blocked'
        flash(f"Doctor {doctors.username} has been blocked!" , "danger")
    else:
        doctors.status = 'active'
        flash(f"Doctor {doctors.username} has been unblocked!" , "success")
    
    db.session.commit()
    return redirect(url_for('admin_dashboard'))


#Delete Doctor route
@app.route("/delete_doctor/<int:doctor_id>" , methods = ['GET','POST'])
def delete_doctor(doctor_id):
    doctors = Doctor.query.get_or_404(doctor_id)
    db.session.delete(doctors)
    db.session.commit()
    flash(f"Doctor {doctors.username} deleted successfully!" , "danger")
    return redirect(url_for('admin_dashboard'))


#doctor Dashboard route
@app.route('/doctor/<int:doctor_id>')
def doctor_dashboard(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    appointments = Appointment.query.filter_by(doctor_id=doctor_id).all()
    return render_template("doctor_dashboard.html", doctor=doctor, appointments=appointments)



# availability route for doctor  (by AI )
@app.route('/doctor_availability/<int:doctor_id>', methods=['GET', 'POST'])
def doctor_availability(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)

    # Generate next 7 days
    next_7_days = [(datetime.today() + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(7)]

    # Load existing availability safely as dictionary
    current_availability = {}
    if doctor.availability:
        try:
            loaded = json.loads(doctor.availability)
            if isinstance(loaded, dict):
                current_availability = loaded
            else:
                current_availability = {}  # fallback if JSON is list or invalid
        except:
            current_availability = {}

    if request.method == 'POST':
        updated_availability = {}
        for day in next_7_days:
            start_time = request.form.get(f"{day}_start")
            end_time = request.form.get(f"{day}_end")
            if start_time and end_time:
                updated_availability[day] = {"start": start_time, "end": end_time}

        # Save as JSON string in DB
        doctor.availability = json.dumps(updated_availability)
        db.session.commit()
        flash("Availability updated successfully!", "success")
        return redirect(url_for('doctor_dashboard', doctor_id=doctor_id))

    return render_template('doctor_availability.html', doctor=doctor, next_7_days=next_7_days, current_availability=current_availability)


# view doctor details
@app.route("/view_doctors")
def view_doctors():
    doctors = Doctor.query.all()
    return render_template("view_doctors.html", doctors=doctors)

# doctor details route
@app.route("/doctor_details/<int:doctor_id>")
def doctor_details(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)

    # Load availability (JSON)
    availability = {}
    if doctor.availability:
        try:
            availability = json.loads(doctor.availability)
        except:
            availability = {}

    return render_template("doctor_details.html", doctor=doctor, availability=availability)

# book appointment Route
@app.route("/book_appointment/<int:doctor_id>", methods=["GET", "POST"])
def book_appointment(doctor_id):
    if 'role' not in session or session['role'] != 'patient':
        flash("Please login as a Patient to book an appointment!", "danger")
        return redirect(url_for("login"))

    doctor = Doctor.query.get_or_404(doctor_id)
    patient = Patient.query.get_or_404(session['user_id'])

    # Load availability
    availability = {}
    if doctor.availability:
        try:
            availability = json.loads(doctor.availability)
        except:
            availability = {}

    if request.method == "POST":
        appointment_date = request.form.get("date")
        appointment_time = request.form.get("time")
        reason = request.form.get("reason")

        if not appointment_date or not appointment_time:
            flash("Please select date and time!", "warning")
            return redirect(url_for("book_appointment", doctor_id=doctor_id))

        # Convert to datetime objects
        date_obj = datetime.strptime(appointment_date, "%Y-%m-%d").date()
        time_obj = datetime.strptime(appointment_time, "%H:%M").time()

        # Save appointment
        new_appt = Appointment(patient_id=patient.id, doctor_id=doctor.id, appointment_date=date_obj, appointment_time=time_obj, reason_for_visit=reason, appointment_status="booked")
        db.session.add(new_appt)
        db.session.commit()

        flash("Appointment Booked Successfully!", "success")
        return redirect(url_for("patient_dashboard", patient_id=patient.id))

    return render_template("book_appointment.html", doctor=doctor, availability=availability)

# Cancel appointment 
@app.route("/cancel_appointment/<int:appointment_id>")
def cancel_appointment(appointment_id):

    # User must be logged in
    if 'role' not in session:
        flash("Please login first!", "danger")
        return redirect(url_for("login"))

    appointment = Appointment.query.get_or_404(appointment_id)

    # Patient can cancel only THEIR own appointments
    if session['role'] == 'patient' and appointment.patient_id != session['user_id']:
        flash("You are not allowed to cancel this appointment!", "danger")
        return redirect(url_for("patient_dashboard", patient_id=session['user_id']))

    # Doctor can cancel only THEIR own appointments
    if session['role'] == 'doctor' and appointment.doctor_id != session['user_id']:
        flash("You are not allowed to cancel this appointment!", "danger")
        return redirect(url_for("doctor_dashboard", doctor_id=session['user_id']))

    # If already canceled or completed
    if appointment.appointment_status in ["canceled", "completed"]:
        flash("This appointment cannot be canceled ", "warning")
        return redirect(url_for("patient_dashboard" if session['role']=="patient" 
            else "doctor_dashboard",patient_id=session['user_id'] if session['role']=="patient" else session['user_id']))

    appointment.appointment_status = "canceled"
    db.session.commit()

    flash("Appointment canceled successfully!", "success")

    if session['role'] == "patient":
        return redirect(url_for("patient_dashboard", patient_id=session['user_id']))
    else:
        return redirect(url_for("doctor_dashboard", doctor_id=session['user_id']))


# Mark appointment as completed 
@app.route("/complete_appointment/<int:appointment_id>")
def complete_appointment(appointment_id):

    if 'role' not in session or session['role'] != 'doctor':
        flash("Only doctors can complete appointments!", "danger")
        return redirect(url_for("login"))

    appointment = Appointment.query.get_or_404(appointment_id)

    # Check doctor owns the appointment
    if appointment.doctor_id != session['user_id']:
        flash("You are not allowed to modify this appointment!", "danger")
        return redirect(url_for("doctor_dashboard", doctor_id=session['user_id']))

    # If already canceled or completed
    if appointment.appointment_status in ["canceled", "completed"]:
        flash("This appointment cannot be marked as completed.", "warning")
        return redirect(url_for("doctor_dashboard", doctor_id=session['user_id']))

    appointment.appointment_status = "completed"
    db.session.commit()

    flash("Appointment marked as completed!", "success")
    return redirect(url_for("doctor_dashboard", doctor_id=session['user_id']))


# search route for patient to search doctors 
@app.route("/patient/search_doctor", methods=["GET", "POST"])
def patient_search_doctor():
    # Only patients can access this
    if 'role' not in session or session['role'] != 'patient':
        flash("Please login as a patient to search doctors.", "danger")
        return redirect(url_for("login"))

    search_results = []

    if request.method == "POST":
        search_name = request.form.get("doctor_name")
        if search_name:
            # Fully case-insensitive search
            search_results = Doctor.query.filter(func.lower(Doctor.username).like(f"%{search_name.lower()}%")).all()
        else:
            flash("Please enter a doctor's name to search.", "warning")
            return redirect(url_for("patient_search_doctor"))

    return render_template("result_search_doctor.html", search_results=search_results)


# search route for appointment 
from sqlalchemy import func

@app.route("/search_appointments", methods=["GET", "POST"])
def search_appointments():
    if "role" not in session:
        flash("Please login first.", "danger")
        return redirect(url_for("login"))

    doctor_name = request.form.get("doctor_name", "").strip()
    patient_name = request.form.get("patient_name", "").strip()
    department = request.form.get("department", "").strip()
    date_input = request.form.get("date", "").strip()

    query = Appointment.query.join(Patient).join(Doctor)

    # Doctor name filter
    if doctor_name:
        query = query.filter(func.lower(Doctor.username).like(f"%{doctor_name.lower()}%"))

    # Patient name filter
    if patient_name:
        query = query.filter(func.lower(Patient.username).like(f"%{patient_name.lower()}%"))

    # Department filter
    if department:
        query = query.filter(func.lower(Doctor.department).like(f"%{department.lower()}%"))

    # Date filter
    if date_input:
        try:
            date_value = datetime.strptime(date_input, "%Y-%m-%d").date()
            query = query.filter(Appointment.appointment_date == date_value)
        except:
            flash("Invalid date format.", "warning")

    results = query.all()

    return render_template("search_appointment_results.html", results=results)


'''
# Treatment route for adding treatment details
@app.route("/treatment/<int:appointment_id>", methods=["GET", "POST"])
def treatment(appointment_id):
    # Check login
    if "role" not in session or session["role"] != "doctor":
        flash("Please login as a doctor to add treatment.", "danger")
        return redirect(url_for("login"))

    doctor_id = session.get("doctor_id")
    appointment = Appointment.query.get_or_404(appointment_id)

    # Ensure this doctor owns the appointment
    if appointment.doctor_id != doctor_id:
        flash("Unauthorized access!", "danger")
        return redirect(url_for("doctor_dashboard"))

    patient = Patient.query.get(appointment.patient_id)

    if request.method == "POST":
        diagnosis = request.form.get("diagnosis")
        prescription = request.form.get("prescription")
        notes = request.form.get("notes")
        treatment_date_str = request.form.get("treatment_date")
        follow_up_date_str = request.form.get("follow_up_date")

        # Validate required fields
        if not diagnosis or not prescription or not treatment_date_str:
            flash("Diagnosis, Prescription, and Treatment Date are required.", "warning")
            return redirect(url_for("treatment", appointment_id=appointment_id))

        # Convert dates from string to datetime.date
        try:
            treatment_date = datetime.strptime(treatment_date_str, "%Y-%m-%d").date()
            follow_up_date = datetime.strptime(follow_up_date_str, "%Y-%m-%d").date() if follow_up_date_str else None
        except ValueError:
            flash("Invalid date format. Use YYYY-MM-DD.", "warning")
            return redirect(url_for("treatment", appointment_id=appointment_id))

        new_treatment = Treatment(doctor_id=doctor_id, patient_id=patient.id, appointment_id=appointment_id, diagnosis=diagnosis, prescription=prescription, treatment_date=treatment_date, follow_up_date=follow_up_date, notes=notes)
        db.session.add(new_treatment)

        # Mark appointment as completed
        appointment.appointment_status = "completed"

        db.session.commit()
        flash("Treatment added successfully!", "success")
        return redirect(url_for("doctor_dashboard" , doctor_id=doctor_id))

    return render_template("treatment.html", appointment=appointment, patient=patient)    '''


# change patients Status route 
@app.route('/change_patient_status/<int:patient_id>', methods=['GET','POST'])
def change_patient_status(patient_id):
    patients = Patient.query.get_or_404(patient_id)
    if patients.status == 'active':
        patients.status = 'blocked'
        flash(f"Patient {patients.username} has been blocked!" , "danger")
    else:
        patients.status = 'active'
        flash(f"Patient {patients.username} has been unblocked!" , "success")
    
    db.session.commit()
    return redirect(url_for('admin_dashboard'))


#Delete patient route
@app.route("/delete_patient/<int:patient_id>" , methods = ['GET','POST'])
def delete_patient(patient_id):
    patients = Patient.query.get_or_404(patient_id)
    db.session.delete(patients)
    db.session.commit()
    flash(f"Patient {patients.username} deleted successfully!" , "danger")
    return redirect(url_for('admin_dashboard'))

'''
# patient History route
@app.route("/patient_history/<int:patient_id>")
def patient_history(patient_id):
    # Check if user is logged in
    if 'role' not in session:
        flash("Please login first!", "danger")
        return redirect(url_for("login"))

    if session['role'] not in ['admin', 'doctor', 'patient']:
        flash("Unauthorized access!", "danger")
        return redirect(url_for("login"))

    if session['role'] == 'patient' and session['user_id'] != patient_id:
        flash("You can only view your own history.", "danger")
        return redirect(url_for("patient_dashboard", patient_id=session['user_id']))

    patient = Patient.query.get_or_404(patient_id)
    appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(Appointment.appointment_date.desc()).all()
    treatments = Treatment.query.filter_by(patient_id=patient_id).order_by(Treatment.treatment_date.desc()).all()
    return render_template("patient_history.html", patient=patient, appointments=appointments , treatments=treatments)
'''

# patient Dashboard route
@app.route("/patient/<int:patient_id>")
def patient_dashboard(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    appointments = Appointment.query.filter_by(patient_id=patient_id).all()
    treatments = Treatment.query.filter_by(patient_id=patient_id).all()
    return render_template("patient_dashboard.html", patient=patient, appointments=appointments, treatments=treatments)

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out successfully!", "success")
    return redirect(url_for("login"))

if __name__ == '__main__':
    initialising_admin()
    app.run(debug=True, port=8000)


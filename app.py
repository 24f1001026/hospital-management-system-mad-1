from flask import Flask , render_template , request , url_for , redirect , flash , session 
from models import db , Admin , Doctor , Patient , Appointment , Treatment , Department
from werkzeug.security import generate_password_hash , check_password_hash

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
            flash(" Username or Email already exists! Please choose a different username or email.")
            return redirect(url_for('registration'))

        # Create a new Patient instance and add it to the database
        new_patient = Patient(username=username, mobile=mobile, email=email, password=hashed_password)

        db.session.add(new_patient)
        db.session.commit()
        flash("Registration Successful! Please Login to Continue." , "success")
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
                # Check if doctor or patient is blocked 
                if (role == "doctor" or role == "patient") and user.status == 'blocked':
                    flash("Your account has been blocked by admin. Please contact support.")
                    return redirect(url_for('login'))
                
                session['user_id'] = user.id
                session['role'] = role
                flash(f"Login Successful!    You logged in as {role}")
                return redirect(url_for(f"{role}_dashboard"))            # redirect to dhashborad of respective role   
            else:
                flash("Invalid Password! Please try again.")
        
        else:
            flash(f"No {role} found with that username. Please try again.")
    
    return render_template("login.html")


@app.route("/admin_dashboard")
def admin_dashboard():
    doctors = Doctor.query.all()
    departments = Department.query.all()
    doctors = Doctor.query.all()
    return render_template("admin_dashboard.html" , departments = departments , doctors=doctors)




@app.route("/patient_dashboard")
def patient_dashboard():
    return render_template("patient_dashboard.html")


@app.route("/create_department", methods=['GET', 'POST'])
def create_department():
    if request.method == 'POST':
        department_name = request.form['department_name']
        department_description = request.form['department_description']

        # Creating new department instance and adding it to the database
        new_department = Department(department_name=department_name,department_description=department_description,managed_by_admin_id=session['user_id'])  # assuming session stores admin ID

        db.session.add(new_department)
        db.session.commit()

        flash("Department Created Successfully!", "success")
        return redirect(url_for('admin_dashboard'))
        
    return render_template("create_department.html")


@app.route("/edit_department/<int:department_id>", methods=['GET', 'POST'])
def edit_department(department_id):
    department = Department.query.get_or_404(department_id)

    if request.method == 'POST':
        department.department_name = request.form['department_name']
        department.department_description = request.form['department_description']

        db.session.commit()
        flash("Department details updated successfully!", "info")
        return redirect(url_for('admin_dashboard'))

    return render_template("edit_department.html", department=department)


@app.route("/delete_department/<int:department_id>", methods=['GET', 'POST'])
def delete_department(department_id):
    department = Department.query.get_or_404(department_id)
    db.session.delete(department)
    db.session.commit()
    flash("Department deleted successfully!", "danger")
    return redirect(url_for('admin_dashboard'))



@app.route("/create_doctor" , methods = ['GET' , 'POST'])
def create_doctor():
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
            flash(" Username or Email already exists! Please choose a different username or email.")
            return redirect(url_for('create_doctor'))
        
        # Creating new doctor instance and adding it to the database
        new_doctor = Doctor(username=username, email=email, mobile=mobile, password=hashed_password, department=department, created_by_admin_id=session['user_id'])

        db.session.add(new_doctor)
        db.session.commit()

        flash("Doctor Created Successfully!")
        return redirect(url_for('admin_dashboard'))
        
    return render_template("create_doctor.html")


@app.route("/edit_doctor/<int:doctor_id>" , methods = ['GET' , 'POST'])
def edit_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)

    if request.method == 'POST':
        doctor.username = request.form['username']
        doctor.email = request.form['email']
        doctor.mobile = request.form['mobile']
        doctor.password = generate_password_hash(request.form['password'] , method = 'pbkdf2:sha256')

        doctor.department = request.form['department']

        db.session.commit()
        flash("Doctor details updated successfully!")
        return redirect(url_for('admin_dashboard'))

    return render_template("edit_doctor.html", doctor=doctor)


@app.route('/change_doctor_status/<int:doctor_id>', methods=['GET','POST'])
def change_doctor_status(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    if doctor.status == 'active':
        doctor.status = 'blocked'
        flash(f"Doctor {doctor.username} has been blocked!")
    else:
        doctor.status = 'active'
        flash(f"Doctor {doctor.username} has been unblocked!")
    
    db.session.commit()
    return redirect(url_for('admin_dashboard'))

@app.route("/delete_doctor/<int:doctor_id>" , methods = ['GET','POST'])
def delete_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    db.session.delete(doctor)
    db.session.commit()
    flash("Doctor deleted successfully!")
    return redirect(url_for('admin_dashboard'))


@app.route("/doctor_dashboard")
def doctor_dashboard():
    return render_template("doctor_dashboard.html")


if __name__ == '__main__':
    initialising_admin()
    app.run(debug=True, port=8000)


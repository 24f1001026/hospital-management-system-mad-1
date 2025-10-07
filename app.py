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

        existing_admin = Admin.query.filter_by(admin_username='Ayush30').first()
        if not existing_admin:
            admin = Admin(admin_username='Ayush30', admin_email='Ayush@example.com',admin_mobile='1234567890', admin_password='admin123')
            db.session.add(admin)
            db.session.commit()

@app.route("/")
def home():
    return render_template("home.html")



@app.route("/registration" , methods = ['GET' , 'POST'])
def registration():
    if request.method == 'POST':
        patient_username = request.form['patient_username']
        patient_mobile = request.form['patient_mobile']
        patient_email = request.form['patient_email']
        patient_password = request.form['patient_password']

        # hash the patient_password here for security 
        hashed_patient_password = generate_password_hash(patient_password , method = 'pbkdf2:sha256')


        # For Checking if the patient_username already exists or not 
        existing_user = Patient.query.filter_by(patient_username=patient_username).first()
        if existing_user:
            flash("Username already exists! Please choose a different username.")
            return redirect(url_for('registration'))

        # Create a new Patient instance and add it to the database
        new_patient = Patient(patient_username=patient_username, patient_mobile=patient_mobile, patient_email=patient_email, patient_password=hashed_patient_password)

        db.session.add(new_patient)
        db.session.commit()
        flash("Registration Successful! Please Login to Continue." , "success")
        return redirect(url_for('login'))
    return render_template("registration.html")



@app.route("/login" , methods = ['GET' , 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        username = request.form['username']
        password = request.form['password']
        user = None


        # defining user as role
        if user == 'admin':
            user = Admin.query.filter_by(admin_username=username).first()

        elif user == 'doctor':
            user = Doctor.query.filter_by(doctor_username=username).first()

        elif user == 'patient':
            user = Patient.query.filter_by(patient_username=username).first()


        # Check Password and login user
        if user :
            if check_password_hash(user.admin_password , password) or check_password_hash(user.doctor_password , password) or check_password_hash(user.patient_password , password):
                session['user_id'] = user.id
                session['role'] = role
                flash("Login Successful!" , "success")

                if role == 'admin':
                    return redirect(url_for('admin_dashboard'))
                elif role == 'doctor':
                    return redirect(url_for('doctor_dashboard'))
                elif role == 'patient':
                    return redirect(url_for('patient_dashboard'))
            else:
                flash("Invalid Password! Please try again.")

    return render_template("login.html")



            


@app.route("/admin_dashboard")
def admin_dashboard():
    return render_template("admin_dashboard.html")


@app.route("/doctor_dashboard")
def doctor_dashboard():
    return render_template("doctor_dashboard.html")

@app.route("/patient_dashboard")
def patient_dashboard():
    return render_template("patient_dashboard.html")


if __name__ == '__main__':
    initialising_admin()
    app.run(debug=True, port=8000)


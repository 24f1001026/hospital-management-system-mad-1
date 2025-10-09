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
            admin = Admin(username='Ayush30', email='Ayush@example.com',mobile='1234567890', password='admin123')
            admin1 = Admin(username='Batman', email='batman@example.com',mobile='3454567890', password='admin1234')
            db.session.add(admin)
            db.session.commit()

@app.route("/")
def home():
    return render_template("home.html")



@app.route("/registration" , methods = ['GET' , 'POST'])
def registration():
    if request.method == 'POST':
        username = request.form['username']
        mobile = request.form['mobile']
        email = request.form['email']
        password = request.form['password']

        # hash the patient_password here for security 
        hashed_patient_password = generate_password_hash(password , method = 'pbkdf2:sha256')


        # For Checking if the patient_username already exists or not 
        existing_user = Patient.query.filter((Patient.username == username) | (Patient.email == email)).first()
        if existing_user:
            flash(" Username or Email already exists! Please choose a different username or email.")
            return redirect(url_for('registration'))

        # Create a new Patient instance and add it to the database
        new_patient = Patient(username=username, mobile=mobile, email=email, password=hashed_patient_password)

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
        if role == 'admin':
            user = Admin.query.filter_by(admin_username=username).first()

        elif role == 'doctor':
            user = Doctor.query.filter_by(doctor_username=username).first()

        elif role == 'patient':
            user = Patient.query.filter_by(patient_username=username).first()


               # Check password and login
        if user:
            if check_password_hash(user.password, password):
               session['user_id'] = user.id
               session['role'] = role
               flash(f"Logged in as {role}", "success")
               return redirect(url_for(f"{role}_dashboard"))  # redirect to respective dashboard
            else:
               flash("Incorrect password", "danger")   
        else:
           flash(f"No {role} found with that username", "danger")
    return render_template('login.html')
  

  
  


            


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


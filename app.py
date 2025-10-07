from flask import Flask , render_template
from models import db , Admin , Doctor , Patient , Appointment , Treatment , Department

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


@app.route("/login")
def login():
    return render_template("login.html")



@app.route("/registration")
def registration():
    return render_template("registration.html")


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


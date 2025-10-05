from flask import Flask , render_template
from models import db , Admin , Doctor , Patient , Appointment , treatment , department

app = Flask(__name__)

app.config['SECRET_KEY'] = 'Ayush3026#'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///HMS.db'

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login")
def login():
    return render_template("login.html")



@app.route("/registration")
def registration():
    return render_template("registration.html")



if __name__ == '__main__':
    app.run(debug=True, port=8000)


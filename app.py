from flask import Flask , render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login")
def login():
    return render_template("login.html")



@app.route("/registration")
def registration():
    return render_template("registration.html")



app.run(debug=True , port=8000)



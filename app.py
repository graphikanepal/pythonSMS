from flask import Flask, render_template, request, redirect, session
import sqlite3


app = Flask(__name__)

app.secret_key = "any_random_secret_string"

#Create database and table
con = sqlite3.connect("database.db")

con.execute(""" 
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT UNIQUE,
    pass TEXT
)
""")

con.commit()
con.close()

@app.route('/', methods=["GET", "POST"])
def home():
    con = sqlite3.connect("database.db")
    data = con.execute("SELECT * FROM users").fetchall()
    con.close()

    #For Login
    error = None

    if request.method == "POST":
        user = request.form.get("user")
        pwd = request.form.get("pass")

        con = sqlite3.connect("database.db")
        account = con.execute(
            "SELECT * FROM users WHERE user=? AND pass=?",
            (user,pwd)
        ).fetchone()
        con.close()

        if account:
            session["user"] = account[1]
            return redirect("/dashboard")
        else:
            error = "Invalid Username or Password"

    return render_template("index.html", users=data, error=error)

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html")

@app.route("/signup", methods=["GET"])
def signup():
    return render_template("signup.html")

@app.route("/logout")
def logout():
    return redirect("/")


@app.route("/signup", methods=["POST"])
def signup_submit():
    user = request.form["user"]
    pwd = request.form["pass"]

    #Insert data into database
    con = sqlite3.connect("database.db")

    con.execute("INSERT INTO users (user, pass) VALUES(?,?)",
                (user, pwd)
            )

    con.commit()
    con.close()

    return redirect("/")

if __name__ == '__main__':
    app.run(debug=True)


    #Testing after git connected
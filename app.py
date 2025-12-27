from flask import Flask, render_template, request, redirect, url_for, session
from tinydb import TinyDB, Query
from datetime import datetime

app = Flask(__name__)
app.secret_key = "dev-secret-for-demo-only"


XOR_KEY = "mykey"

db = TinyDB("database.json")
users = db.table("users")
messages = db.table("messages")
User = Query()

if not users.search(User.username == "admin"):
    users.insert({
        "username": "admin",
        "password": "admin",
        "role": "admin"
    })

def xor_encrypt(text):
    return "".join(
        chr(ord(c) ^ ord(XOR_KEY[i % len(XOR_KEY)]))
        for i, c in enumerate(text)
    )

@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = users.get(User.username == request.form["username"])
        if user and user["password"] == request.form["password"]:
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("home"))
        return "Invalid Credentials"
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        if users.search(User.username == request.form["username"]):
            return "User already exists"

        users.insert({
            "username": request.form["username"],
            "email": request.form["email"],
            "password": request.form["password"],
            "role": "user"
        })
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/home")
def home():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("home.html")

@app.route("/send", methods=["GET", "POST"])
def send():
    if "username" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        messages.insert({
            "sender": session["username"],
            "receiver": request.form["receiver"],
            "message": xor_encrypt(request.form["message"]),  # encrypt on write
            "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })
        return redirect(url_for("inbox"))

    return render_template("send.html")

@app.route("/inbox")
def inbox():
    if "username" not in session:
        return redirect(url_for("login"))

    inbox_msgs = messages.search(
        Query().receiver == session["username"]
    )
    formatted = [
        (m["sender"], xor_encrypt(m["message"]), m["time"])
        for m in inbox_msgs
    ]

    return render_template("inbox.html", messages=formatted)

@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return "Access Denied"

    all_msgs = [
        (m["sender"], m["receiver"], m["message"], m["time"])
        for m in messages.all()
    ]

    return render_template("admin.html", messages=all_msgs)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)

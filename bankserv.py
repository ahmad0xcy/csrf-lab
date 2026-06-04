from flask import Flask, request, session, render_template, redirect

app = Flask(__name__)
app.secret_key = "secret123"

users = {
    "ahmad": {"password": "123", "balance": 1000},
    "attacker": {"password": "123", "balance": 0}
}

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users:
            return "User already exists"

        users[username] = {"password": password, "balance": 500}
        return "Account created"

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users and users[username]["password"] == password:
            session["user"] = username
            return redirect("/dashboard")

        return "Invalid credentials"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    user = session.get("user")
    if not user:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        user=user,
        balance=users[user]["balance"]
    )


@app.route("/send")
def send_page():
    user = session.get("user")
    if not user:
        return redirect("/login")

    return render_template("send.html")


@app.route("/api/transfer", methods=["POST"])
def transfer():
    user = session.get("user")
    if not user:
        return "Not logged in"

    to = request.form.get("to")
    amount = int(request.form.get("amount"))

    if to not in users:
        return "Receiver not found"

    if users[user]["balance"] < amount:
        return "Insufficient balance"

    users[user]["balance"] -= amount
    users[to]["balance"] += amount

    return f"{amount}$ sent from {user} to {to}"


@app.route("/")
def home():
    return redirect("/login")


if __name__ == "__main__":
    app.run(port=5000, debug=True)

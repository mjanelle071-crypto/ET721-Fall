
from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)

# Secret key for sessions
app.secret_key = "janelle_authentication_2026"


# -------------------------
# DATABASE CONNECTION
# -------------------------


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="flaskuser",
        password="flask123",
        database="authentication_db"
    )



# -------------------------
# LOGIN REQUIRED
# -------------------------

def login_required(route):
    @wraps(route)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.")
            return redirect(url_for("login"))
        return route(*args, **kwargs)
    return wrapper


# -------------------------
# LOADING PAGE
# -------------------------

@app.route('/')
def home():
    return redirect(url_for('login'))


# -------------------------
# LOGIN ROUTE
# -------------------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        if user and check_password_hash(user['password'], password):

            session['user_id'] = user['id']
            session['username'] = user['username']

            flash("Login successful!")

            return redirect(url_for('dashboard'))

        else:
            flash("Incorrect email or password.")

    return render_template("login.html")


# -------------------------
# SIGNUP ROUTE
# -------------------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        hashed_password = generate_password_hash(password)

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email = %s OR username = %s",
            (email, username)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            connection.close()

            flash("Username or email already exists.")
            return redirect(url_for('signup'))

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
            (username, email, hashed_password)
        )

        connection.commit()

        cursor.close()
        connection.close()

        flash("Account created successfully! Please log in.")

        return redirect(url_for('login'))

    return render_template('signup.html')


# -------------------------
# DASHBOARD
# -------------------------

@app.route('/dashboard')
@login_required
def dashboard():

    return render_template(
        "dashboard.html",
        username=session['username']
    )


# -------------------------
# LOGOUT
# -------------------------

@app.route('/logout')
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect(url_for('login'))


# -------------------------
# RUN APP
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)

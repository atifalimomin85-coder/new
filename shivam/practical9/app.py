from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)

app.secret_key = "atif_secret_key"


# ==========================
# Database Connection
# ==========================

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# ==========================
# Create Table
# ==========================

def create_table():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


create_table()

print("Database Location:")
print(os.path.abspath("database.db"))


# ==========================
# Home Page
# ==========================

@app.route('/')
def home():
    return render_template('home.html')


# ==========================
# Registration Page
# ==========================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO users
            (username,email,password)
            VALUES(?,?,?)
            """,
            (username, email, password)
        )

        conn.commit()

        # Check Inserted Data
        users = conn.execute(
            "SELECT * FROM users"
        ).fetchall()

        print("Current Users:")
        for user in users:
            print(dict(user))

        conn.close()

        return redirect(url_for('login'))

    return render_template('register.html')


# ==========================
# Login Page
# ==========================

@app.route('/login', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()

        user = conn.execute(
            """
            SELECT *
            FROM users
            WHERE username=? AND password=?
            """,
            (username, password)
        ).fetchone()

        conn.close()

        if user:

            session['user_id'] = user['id']
            session['username'] = user['username']
            session['email'] = user['email']

            return redirect(url_for('profile'))

        else:
            error = "Invalid Username or Password"

    return render_template('login.html', error=error)


# ==========================
# Profile Page
# ==========================

@app.route('/profile')
def profile():

    if 'username' not in session:
        return redirect(url_for('login'))

    return render_template(
        'profile.html',
        username=session['username'],
        email=session['email']
    )


# ==========================
# Logout
# ==========================

@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('home'))


# ==========================
# Show All Users
# ==========================

@app.route('/users')
def users():

    conn = get_db_connection()

    all_users = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

    conn.close()

    result = ""

    for user in all_users:

        result += f"""
        ID: {user['id']} <br>
        Username: {user['username']} <br>
        Email: {user['email']} <br>
        Password: {user['password']} <br><br>
        """

    return result


# ==========================
# Run Application
# ==========================

if __name__ == '__main__':
    app.run(debug=True)
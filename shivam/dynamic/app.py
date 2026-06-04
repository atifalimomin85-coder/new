from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "smartedu_secret_key"


# DATABASE CREATION
def create_tables():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        roll_no TEXT,
        course TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll_no TEXT,
        name TEXT,
        email TEXT,
        course TEXT,
        grade REAL
    )
    """)

    conn.commit()
    conn.close()


create_tables()


# HOME
@app.route('/')
def home():
    return render_template("home.html")


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == "POST":

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']
        roll_no = request.form['roll_no']
        course = request.form['course']

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        try:

            cur.execute("""
            INSERT INTO users
            (name,email,password,role,roll_no,course)
            VALUES(?,?,?,?,?,?)
            """,
            (name,email,password,role,roll_no,course))

            conn.commit()

        except:
            return "Email already exists"

        finally:
            conn.close()

        return redirect('/login')

    return render_template("register.html")


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == "POST":

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute("""
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (email,password))

        user = cur.fetchone()

        conn.close()

        if user:

            session['user_id'] = user[0]
            session['name'] = user[1]
            session['email'] = user[2]
            session['role'] = user[4]
            session['roll_no'] = user[5]
            session['course'] = user[6]

            if user[4] == "Teacher":
                return redirect('/admin_dashboard')

            return redirect('/student_dashboard')

        return "Invalid Email or Password"

    return render_template("login.html")


# STUDENT DASHBOARD
@app.route('/student_dashboard')
def student_dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    return render_template(
        "student_dashboard.html",
        name=session['name'],
        roll_no=session['roll_no'],
        course=session['course']
    )


# ADMIN DASHBOARD
@app.route('/admin_dashboard')
def admin_dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    conn.close()

    return render_template(
        "admin_dashboard.html",
        students=students
    )


# ADD STUDENT
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():

    if request.method == "POST":

        roll_no = request.form['roll_no']
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']
        grade = request.form['grade']

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO students
        (roll_no,name,email,course,grade)
        VALUES(?,?,?,?,?)
        """,
        (roll_no,name,email,course,grade))

        conn.commit()
        conn.close()

        return redirect('/admin_dashboard')

    return render_template("add_student.html")


# LOGOUT
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
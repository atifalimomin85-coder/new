from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store User Data
users = {}

# Home Page
@app.route('/')
def home():
    return render_template('home.html')

# Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        users['username'] = username
        users['email'] = email
        users['password'] = password

        return redirect(url_for('login'))

    return render_template('register.html')

# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == users.get('username') and password == users.get('password'):
            return redirect(url_for('profile'))
        else:
            error = "Invalid Username or Password"

    return render_template('login.html', error=error)

# Profile Page
@app.route('/profile')
def profile():
    return render_template('profile.html')

if __name__ == '__main__':
    app.run(debug=True)
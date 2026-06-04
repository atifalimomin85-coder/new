from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']

    return f"""
    <h2>Registration Successful!</h2>
    <p>Name: {name}</p>
    <p>Email: {email}</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
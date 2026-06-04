from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')


@app.route('/check', methods=['POST'])
def check():

    username = request.form['username']
    password = request.form['password']

    if username == "shivam" and password == "12345":
        message = "Login Successful"
    else:
        message = "Invalid Username or Password"

    return render_template(
        'result.html',
        message=message
    )


if __name__ == '__main__':
    app.run(debug=True)
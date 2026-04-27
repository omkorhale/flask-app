from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

if __name__ == '__main__':
    app.run(debug=True, port=5001)

@app.route('/log ')
def login():
    return "Login Page"
Flask-Login==0.6.2

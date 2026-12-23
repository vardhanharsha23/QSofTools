from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def startupMsg():
    return "Welcome to Flask!"

if __name__ == '__main__':
    app.run(debug=True)

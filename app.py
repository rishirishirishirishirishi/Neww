from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1> Hello World </h1>"

@app.route('/a')
def away():
    return render_template('hello.html')

if __name__=="__main__":
    app.run(debug=True)
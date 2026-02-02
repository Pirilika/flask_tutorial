from flask import Flask, redirect, url_for
from markupsafe import escape

app = Flask(__name__)


@app.route("/")
@app.route("/hello")
def hello_world():
    return "<h1>おはよう！世界！</h1>"

@app.route("/goodbye")
def goodbye():
    return "さようなら！ また明日！"

@app.route("/<string:name>")
def greet_user(name):
    return f"Hello, {escape(name)}"

with app.test_request_context():
    print(url_for('hello_world'))
    print(url_for('goodbye'))
    print(url_for('greet_user', name='aaa'))


if __name__ == "__main__":
    app.run(debug=True)
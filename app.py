import json
from flask import Flask, render_template, abort
app = Flask(__name__)

with open("data/subjects.json") as f:
    SUBJECTS = json.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/subject/<code>")
def subject(code):
    code = code.upper()
    if code not in SUBJECTS:
        abort(404)
    return render_template("subject.html", code=code, subject=SUBJECTS[code], subjects=SUBJECTS)
           

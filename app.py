import json
from flask import Flask, render_template, abort, request, redirect
app = Flask(__name__)

with open("data/subjects.json") as f:
    SUBJECTS = json.load(f)

def unlocks(code):
    results = []
    for other_code, subject in SUBJECTS.items():
        prereqs = subject["prereqs"]
        all_of = prereqs.get("all", [])
        any_of = prereqs.get("any", [])
        if code in all_of or code in any_of:
            results.append(other_code)
    return results

def find_by_name(q):
    total = []
    q = q.strip().lower()
    for code, subject in SUBJECTS.items():
        name = subject["name"]
        name = name.lower()
        if q in name:
            total.append(code)
    return total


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
    return render_template("subject.html", code=code, subject=SUBJECTS[code], subjects=SUBJECTS, unlocks=unlocks(code))

@app.route("/search")
def search():
    q = request.args.get("q", "")
    q = q.strip().upper()
    if q in SUBJECTS:
        return redirect(f"/subject/{q}")
    else:
        result = find_by_name(q)
        return render_template("results.html", result=result, q=q, subject=SUBJECTS)


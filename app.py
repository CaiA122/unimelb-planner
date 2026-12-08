from flask import Flask
app = Flask(__name__)


@app.route("/")
def home():
    return "UniMelb Subject Planner — coming soon"


@app.route("/about")
def about():
    return "A subject planner tool for UniMelb students"



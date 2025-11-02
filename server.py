from flask import Flask, request, render_template
from markupsafe import escape
from utils import posts_manager as pm

app = Flask(__name__)

@app.route("/")
def main ():

    return render_template("index.html")


@app.route("/posts", methods=["POST", "GET"])

def posts_route ():

    response = pm.posts_manager(request)

    return response

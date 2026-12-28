import os
from auth import auth

from flask import Flask, render_template, request, redirect, session, jsonify

from ai_model import User, analyse_skills, progress, generate_roadmap

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-for-local-testing")
app.register_blueprint(auth)

@app.route("/service-worker.js")
def service_worker():
    response = app.send_static_file("service-worker.js")
    response.headers["Cache-Control"] = "no-cache"
    return response

app.secret_key = "ai_skill_secret_key"
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/second")
def second():
    return render_template("second.html")

@app.route("/third")
def third():
    return render_template("thirdpage.html")

@app.route("/fourth")
def fourth():
    return render_template("fourth.html")

@app.route("/fifth")
def fifth():
    return render_template("fifth.html")

@app.route("/sixth")
def sixth():

    return render_template(
        "sixth.html",
        career=session.get("career"),
        matched=session.get("matched"),
        missing=session.get("missing"),
        score=session.get("score"),
        level=session.get("level"),
        roadmap=session.get("roadmap")
    )

@app.route("/seventh")
def seventh():

    return render_template(
        "seventh.html",
        career=session.get("career"),
        roadmap=session.get("roadmap")
    )

@app.route("/eight")
def eight():

    return render_template(
        "eight.html",
        career=session.get("career"),
        matched=session.get("matched"),
        missing=session.get("missing"),
        score=session.get("score"),
        level=session.get("level"),
        roadmap=session.get("roadmap")
    )


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    career = data.get("career")
    skills = data.get("skills")


    # Convert list into dictionary
    skill_dict = {}

    for item in skills:
        skill_dict[item["skill"]] = item["level"]

    user = User(
        "User",
        career,
        skill_dict,
        3,
        "Daily",
        3,
        []
    )

    print("Career =", career)
    print("Skills =", skills)
    matched, missing, score = analyse_skills(user)

    level = progress(score)

    roadmap = generate_roadmap(missing)

    session["matched"] = matched
    session["missing"] = missing
    session["score"] = score
    session["level"] = level
    session["roadmap"] = roadmap
    session["career"] = career


    print("Score:", score)
    print("Missing:", missing)
    print("Roadmap:", roadmap)

    return redirect("/fifth")
if __name__ == "__main__":
    app.run(debug=True)
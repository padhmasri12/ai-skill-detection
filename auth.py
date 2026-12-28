import os
import secrets
import sqlite3

from flask import Blueprint, abort, redirect, render_template, request, session

auth = Blueprint("auth", __name__)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")


def query(sql, args=()):
    con = sqlite3.connect(DB)
    try:
        with con:
            return con.execute(sql, args).fetchone()
    finally:
        con.close()


query("CREATE TABLE IF NOT EXISTS visitors (email TEXT PRIMARY KEY, name TEXT NOT NULL)")


@auth.before_app_request
def require_login():
    # Only the welcome page, login page and static files are public
    if request.path in ("/", "/login", "/service-worker.js") or request.path.startswith("/static/"):
        return None
    if "user" not in session:
        return redirect("/login")


@auth.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if not session.get("token") or request.form.get("token") != session["token"]:
            abort(400)
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()

        if not name or "@" not in email:
            error = "Please enter your name and a valid email ID."
        else:
            query("INSERT OR REPLACE INTO visitors VALUES (?, ?)", (email, name))
            session.clear()
            session["user"] = email
            session["name"] = name
            return redirect("/second")

    session.setdefault("token", secrets.token_hex(16))
    return render_template("login.html", error=error, token=session["token"])


@auth.route("/logout")
def logout():
    session.clear()
    return redirect("/")
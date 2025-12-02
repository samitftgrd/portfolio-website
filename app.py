from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Sample projects data (you can replace or extend this)
PROJECTS = [
    {
        "title": "Online Bookstore",
        "description": "A Flask-based e-commerce site for books with cart and admin panel.",
        "image": "project1.png",
        "url": "#"
    },
    {
        "title": "Restaurant Landing Page",
        "description": "Responsive site with menu, contact and reservation form.",
        "image": "project2.png",
        "url": "#"
    },
    {
        "title": "Portfolio Template",
        "description": "Clean portfolio template you can buy and customize.",
        "image": "project3.png",
        "url": "#"
    }
]

CONTACTS_CSV = "contacts.csv"

# Ensure contacts file exists
if not os.path.exists(CONTACTS_CSV):
    with open(CONTACTS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "email", "message", "phone"])

@app.route("/")
def index():
    return render_template("index.html", projects=PROJECTS)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        phone = request.form.get("phone", "")
        message = request.form.get("message", "")

        # Save to CSV
        with open(CONTACTS_CSV, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([name, email, message, phone])

        flash("Message sent successfully. Thank you!", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)

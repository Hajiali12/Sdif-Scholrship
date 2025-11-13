from flask import Flask, render_template, request, redirect, flash
import pandas as pd
import os

app = Flask(__name__)
app.secret_key = "sdif_secret_key"  # for flash messages

EXCEL_PATH = "data/applications.xlsx"

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# Create Excel if not exists
if not os.path.exists(EXCEL_PATH):
    df = pd.DataFrame(columns=[
        "Name", "Email", "Phone", "DOB", "Aadhar", "Gender",
        "Address", "School/College", "Class/Year", "Marks", "Reason"
    ])
    df.to_excel(EXCEL_PATH, index=False)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    form_data = {
        "Name": request.form.get("name"),
        "Email": request.form.get("email"),
        "Phone": request.form.get("phone"),
        "DOB": request.form.get("dob"),
        "Aadhar": request.form.get("aadhar"),
        "Gender": request.form.get("gender"),
        "Address": request.form.get("address"),
        "School/College": request.form.get("school"),
        "Class/Year": request.form.get("class"),
        "Marks": request.form.get("marks"),
        "Reason": request.form.get("reason")
    }

    # Append to Excel
    df = pd.read_excel(EXCEL_PATH)
    df = pd.concat([df, pd.DataFrame([form_data])], ignore_index=True)
    df.to_excel(EXCEL_PATH, index=False)

    flash("✅ Your application has been submitted successfully!")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

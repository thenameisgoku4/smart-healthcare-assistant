from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/mobile")
def mobile_home():
    return render_template("mobile/index.html")
@app.route("/slots")
def slots():
    doctor = request.args.get("doctor", "Selected Doctor")
    return render_template("mobile/slots.html", doctor=doctor)


@app.route("/desktop")
def desktop_dashboard():
    return render_template("desktop/dashboard.html")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    symptoms = request.form.getlist("symptoms")

    disease = "Unknown"
    doctor = "General Physician"

    if "fever" in symptoms and "cough" in symptoms:
        disease = "Flu"
        doctor = "General Physician"

    elif "headache" in symptoms and "fatigue" in symptoms:
        disease = "Migraine"
        doctor = "Neurologist"

    elif "fever" in symptoms:
        disease = "Viral Infection"
        doctor = "General Physician"

    return render_template(
        "result.html",
        disease=disease,
        doctor=doctor
    )

    return f"<h2>Predicted Disease: {disease}</h2>"

if __name__ == "__main__":
    app.run(debug=True)

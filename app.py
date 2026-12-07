import os 
from flask import Flask, render_template, request
import joblib
# model = joblib.load('model.pkl') to add the mdoel later
app = Flask(__name__)

@app.route("/", methods=['GET'])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    employee_data = {
        "Employee_ID": request.form.get("employee_id"),
        "Age": int(request.form.get("age")),
        "Department": request.form.get("department"),
        "Job_Role": request.form.get("job_role"),
        "Years_at_Company": float(request.form.get("years_at_company")),
        "Monthly_Income": float(request.form.get("monthly_income")),
        "Distance_from_Home": float(request.form.get("distance_from_home")),
        "Work_Environment_Satisfaction": int(request.form.get("work_env_satisfaction")),
        "Health_Condition": request.form.get("health_condition"),
        "Previous_Absence_Count": int(request.form.get("previous_absence_count")),
    }


    # --- PLACEHOLDER PREDICTION LOGIC (Replace with model.predict later) ---
    # Simple rule-of-thumb placeholder so you can test the UI flow immediately
    if employee_data["Previous_Absence_Count"] >= 4 or employee_data["Work_Environment_Satisfaction"] <= 2:
        prediction_text = "Likely to be Absent (Yes) — [Placeholder Result]"
        status_class = "warning"
    else:
        prediction_text = "Not Likely to be Absent (No) — [Placeholder Result]"
        status_class = "success"
    # -----------------------------------------------------------------------

    return render_template(
        "index.html",
        prediction=prediction_text,
        status_class=status_class,
        submitted_data=employee_data
    )

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
from predictor import predict_absenteeism

app = Flask(__name__)

# Maps each HTML form field name to the model's feature name.
FORM_FIELDS = {
    "age": "Age",
    "department": "Department",
    "job_role": "Job_Role",
    "years_at_company": "Years_at_Company",
    "monthly_income": "Monthly_Income",
    "distance_from_home": "Distance_from_Home",
    "work_env_satisfaction": "Work_Environment_Satisfaction",
    "health_condition": "Health_Condition",
    "previous_absence_count": "Previous_Absence_Count",
}


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    employee_id = request.form.get("employee_id", "").strip()

    # Raw form strings. predictor.validate() converts and checks them,
    # so no int()/float() conversion is needed here.
    model_input = {
        feature: request.form.get(field, "").strip()
        for field, feature in FORM_FIELDS.items()
    }
    submitted = {"Employee_ID": employee_id, **model_input}

    try:
        result = predict_absenteeism(model_input)
    except ValueError as error:
        return render_template(
            "index.html",
            error=str(error),
            submitted_data=submitted,
        ), 400

    is_yes = result["prediction"] == "Yes"
    probability_pct = round(result["probability"] * 100, 1)

    if is_yes:
        prediction_text = f"Likely to be absent (probability {probability_pct}%)"
    else:
        prediction_text = f"Not likely to be absent (probability {probability_pct}%)"

    return render_template(
        "index.html",
        prediction=prediction_text,
        status_class="warning" if is_yes else "success",
        submitted_data=submitted,
    )


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request

from predictor import SCHEMA, predict_absenteeism

app = Flask(__name__)

DEPARTMENTS = SCHEMA["departments"]
HEALTH_CONDITIONS = SCHEMA["health_conditions"]

# HTML form field name -> model feature name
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


def render_form(**extra):
    """Render the page with the dropdown data every view needs."""
    return render_template(
        "index.html",
        departments=DEPARTMENTS,
        health_conditions=HEALTH_CONDITIONS,
        **extra,
    )


@app.route("/", methods=["GET"])
def home():
    return render_form()


@app.route("/predict", methods=["POST"])
def predict():
    employee_id = request.form.get("employee_id", "").strip()

    # Raw strings from the form. predictor.validate() converts and checks them.
    model_input = {
        feature: request.form.get(field, "").strip()
        for field, feature in FORM_FIELDS.items()
    }
    submitted = {"Employee_ID": employee_id, **model_input}

    try:
        result = predict_absenteeism(model_input)
    except ValueError as error:
        return render_form(error=str(error), submitted_data=submitted), 400

    is_yes = result["prediction"] == "Yes"
    return render_form(
        submitted_data=submitted,
        result={
            "answer": "Yes" if is_yes else "No",
            "headline": (
                "Likely to be absent" if is_yes else "Not likely to be absent"
            ),
            "probability_pct": round(result["probability"] * 100, 1),
            "status_class": "warning" if is_yes else "success",
            "employee_id": employee_id,
        },
    )


if __name__ == "__main__":
    app.run(debug=True)

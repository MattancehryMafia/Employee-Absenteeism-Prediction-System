# HR Analytics – Employee Absenteeism Prediction System -https://employee-absenteeism-prediction-system.onrender.com/

## 1. Project Overview

This project uses Data Science and Machine Learning techniques to predict employee absenteeism. It analyses employee-related information to estimate whether an employee is likely to be absent.

The project also includes a Flask web application that allows users to enter employee details and view the prediction.

## 2. Problem Statement

Unexpected employee absences can affect workforce planning and organisational productivity. This project aims to develop a data-driven system that analyses employee information and predicts the likelihood of absenteeism, helping HR departments make more informed workforce management decisions.

## 3. Project Objectives

- Perform exploratory data analysis (EDA) on employee data.
- Identify patterns and factors associated with absenteeism.
- Prepare and preprocess the dataset for machine learning.
- Develop a classification model to predict absenteeism.
- Evaluate the model using appropriate performance metrics.
- Build a Flask web application to accept employee information and display predictions.

## 4. Dataset Description

The project uses an employee absenteeism dataset containing **8,336 records and 15 columns**.

The dataset includes employee information such as:

- Employee ID
- Surname
- Given Name
- Gender
- City
- Age
- Department
- Job Role
- Years at Company
- Absenteeism (target variable: Yes/No)
- Monthly Income
- Distance from Home
- Work Environment Satisfaction
- Health Condition
- Previous Absence Count
The target variable, `Absenteeism`, indicates whether an employee is classified as absent or not absent.
## 5. Technologies Used

The following tools and technologies are used in this project:

- **Python** – Programming language.
- **Jupyter Notebook** – Data analysis, EDA and model development.
- **Pandas** – Data loading and manipulation.
- **NumPy** – Numerical operations.
- **Matplotlib and Seaborn** – Data visualisation.
- **Scikit-learn** – Machine learning and model evaluation.
- **Flask** – Web application backend.
- **HTML and CSS** – Web form and interface.
- **Joblib** – Saving and loading the trained machine learning model.

## 6. Data Quality Checks and Preprocessing

Initial data quality checks were performed to understand the dataset before model development.

The following checks were completed:

| Check | Result |
|---|---:|
| Total records | 8,336 |
| Total columns | 15 |
| Missing values | 0 |
| Duplicate rows | 0 |
| Duplicate Employee IDs | 0 |

Potential anomalies were also identified, including unusually low or high employee ages, unusually high previous absence counts and other values requiring further investigation.

These records were flagged for review rather than automatically removed.

## 7. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset and identify patterns related to employee absenteeism.

### Target Variable Distribution

The target variable contains two equally represented classes:

| Absenteeism | Records | Percentage |
|---|---:|---:|
| No | 4,168 | 50% |
| Yes | 4,168 | 50% |

The target variable is balanced, so there is no apparent class imbalance in the dataset.

### Key Observations

- The dataset contains employee information across different departments and job roles.
- Employee health condition and work environment satisfaction show associations with absenteeism.
- Previous absence count provides additional information about employee absence patterns.
- These observations indicate associations and should not be interpreted as proof of causation.

Further visualisations and analysis can be included as the team finalises its EDA work.
## 8. Machine Learning Model

A Logistic Regression classifier was evaluated as the baseline machine learning model.

The model uses employee-related features, including:

- Gender
- Age
- Department
- Job Role
- Years at Company
- Monthly Income
- Distance from Home
- Work Environment Satisfaction
- Health Condition
- Previous Absence Count

### Model Preprocessing

The baseline pipeline includes:

- Median imputation and standardisation for numerical features.
- Most-frequent imputation and One-Hot Encoding for categorical features.
- Logistic Regression classification.

### Baseline Model Evaluation

The baseline model achieved approximately **85.97% accuracy** on the test dataset.

| Metric | No | Yes |
|---|---:|---:|
| Precision | 0.86 | 0.86 |
| Recall | 0.86 | 0.86 |
| F1-score | 0.86 | 0.86 |

These are baseline results and should be updated if the team selects or trains a different final model.
## 9. Flask Web Application

The project includes a web application developed using Flask.

The application provides an employee input form where users can enter details such as:

- Employee ID
- Age
- Department
- Job Role
- Years at Company
- Monthly Income
- Distance from Home
- Work Environment Satisfaction
- Health Condition
- Previous Absence Count

The application uses an HTML form to collect employee information and sends the submitted details to the Flask backend through the `/predict` route.

The prediction result is then displayed on the webpage.

**Current implementation status:** The form submission and display flow have been tested using temporary placeholder prediction logic. Integration with the trained machine learning model is still pending.

## 10. Project Structure

The main project files include:

```text
Employee_Absenteeism_Team/
│
├── app.py
├── hr_absenteeism_dataset.xlsx
├── logistic_regression_baseline.pkl
├── templates/
│   └── index.html
├── README.md
└── .gitignore
```

Additional notebooks, model files, and supporting files may be included as development progresses.

## 11. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/MattancehryMafia/Employee-Absenteeism-Prediction-System.git
```

### Step 2: Open the project folder

```bash
cd Employee-Absenteeism-Prediction-System
```

### Step 3: Install the current Flask application dependencies

```bash
pip install flask joblib
```

Additional dependencies may be required when the trained model is integrated.

## 12. Running the Application

Run the following command from the project directory:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

The employee input form should appear in the browser.

## 13. Project Status

The project is being developed in stages.

Completed work includes initial data quality checks, baseline classification review, target distribution analysis and the initial Flask input form.

Final model integration, application testing and handover documentation remain subject to completion by the project team.

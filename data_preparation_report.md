# Data Preparation Report (SCRUM-15)

## Dataset
`hr_absenteeism_dataset.xlsx`: 8,336 rows, 15 columns. No missing values, no duplicate rows, no duplicate Employee_ID. Text columns have no stray spaces or case variants. Target `Absenteeism`: 4,168 No (0) and 4,168 Yes (1).

## Unusual values
| Check | Rows | Action |
|---|---|---|
| Age below 18 | 69 | Age set to missing, then filled with the training median |
| Age above 65 | 74 | Kept (possible) |
| Years_at_Company > Age - 14 | 95 | No separate change |
| Previous_Absence_Count > 10 | 86 | Kept (possible) |
| Monthly_Income > 7000 | 25 | Kept (possible) |

## Columns removed
| Column | Reason |
|---|---|
| Employee_ID, Surname, Given_Name | Identifiers and personal information |
| City | Location data, 243 sparse values, not in the assignment list |
| Gender | Protected attribute, not in the assignment list, not on the Flask form. Removing it lowered Logistic Regression CV F1 on training data from about 0.854 to 0.847 (exploratory check) |

`Age` and `Health_Condition` are sensitive but are required by the assignment, so they are kept and flagged.

## Transformations (fitted on training rows only)
| Features | Treatment |
|---|---|
| 6 numeric columns | Median imputation, standard scaling |
| Health_Condition | Ordinal: Poor=0, Fair=1, Good=2 |
| Department, Job_Role | One-hot, unknown categories ignored |

The tree models do not need scaling, but it does not harm them and keeps one shared pipeline.

## Outputs
- `cleaned_dataset.csv`: selected columns, readable values, binary target, `Split` column.
- `cleaned_encoded_dataset.csv`: transformed features, target, `Split`. Use it for inspection. For modelling with cross-validation, use the pipeline on the cleaned file to avoid leakage between folds.
- `preprocessing_pipeline.pkl`: preprocessor fitted on the training rows.

## Validation performed
Row count preserved, no missing or infinite values, target is 0/1, no identifier columns, training numeric means 0 and standard deviations 1, one-hot values 0/1, reloaded pipeline gives identical output.

## Note for the team
SCRUM-21 "Finalize preprocessing pipeline" is assigned to Paul Martin. Agree on one pipeline so that the Flask app does not use two different versions.

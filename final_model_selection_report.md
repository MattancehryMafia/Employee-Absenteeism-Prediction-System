# Final Model Selection Report (SCRUM-20)

## Method
- 8,336 rows; stratified 80/20 split (6,668 train, 1,668 test), `random_state=42`.
- Preprocessing sits inside each scikit-learn pipeline, so it is refitted in every cross-validation fold.
- Hyperparameters tuned with `GridSearchCV` (5-fold, F1) on training data only.
- Positive class: "Yes" (absent). Chance-level CV F1 (dummy model): 0.4934.

## Cross-validation results (training data)
| Model | Accuracy | Precision | Recall | F1 | F1 std | ROC-AUC |
|---|---|---|---|---|---|---|
| Logistic Regression | 0.8514 | 0.8571 | 0.8437 | 0.8503 | 0.0033 | 0.9324 |
| Decision Tree | 0.8406 | 0.8308 | 0.8563 | 0.8429 | 0.0089 | 0.9234 |
| Random Forest | 0.8476 | 0.8520 | 0.8416 | 0.8468 | 0.0077 | 0.9268 |
| **Gradient Boosting** | 0.8509 | 0.8478 | 0.8557 | 0.8517 | 0.0098 | 0.9332 |

## Test results
| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Logistic Regression | 0.8477 | 0.8486 | 0.8465 | 0.8475 | 0.9352 |
| Decision Tree | 0.8531 | 0.8413 | 0.8705 | 0.8556 | 0.9327 |
| Random Forest | 0.8519 | 0.8498 | 0.8549 | 0.8524 | 0.9291 |
| **Gradient Boosting** | 0.8501 | 0.8411 | 0.8633 | 0.8521 | 0.9389 |

## Confusion matrices (test)
| Model | TN | FP | FN | TP |
|---|---|---|---|---|
| Logistic Regression | 708 | 126 | 128 | 706 |
| Decision Tree | 697 | 137 | 108 | 726 |
| Random Forest | 708 | 126 | 121 | 713 |
| Gradient Boosting | 698 | 136 | 114 | 720 |

## Overfitting and underfitting
| Model | Train F1 | CV F1 | Test F1 | Train − test |
|---|---|---|---|---|
| Logistic Regression | 0.8511 | 0.8503 | 0.8475 | 0.0036 |
| Decision Tree | 0.8517 | 0.8429 | 0.8556 | -0.0039 |
| Random Forest | 0.8796 | 0.8468 | 0.8524 | 0.0272 |
| **Gradient Boosting** | 0.8596 | 0.8517 | 0.8521 | 0.0075 |

No model shows serious overfitting (Random Forest has the largest gap) and all are far above chance, so there is no sign of severe underfitting.

## Selection criterion
1. Highest mean CV F1. 2. Models within one standard error (0.0044) are tied; take the highest CV recall. 3. If recall is within 0.005, take the simpler model.

**Tied:** Logistic Regression, Gradient Boosting. **Selected: Gradient Boosting** ({"model__learning_rate": 0.1, "model__max_depth": 3, "model__n_estimators": 50}), which has the higher CV recall of the tied models. Test F1 0.8521, recall 0.8633, ROC-AUC 0.9389.

## Trade-offs
- **Gradient Boosting:** best CV F1 and ROC-AUC on test; less easy to explain, and its CV F1 varies more between folds.
- **Logistic Regression:** nearly the same CV F1, most stable and easiest to explain, but lower recall. It is a sound choice if the team values explainability over recall.
- **Decision Tree:** highest test F1 and recall in this split, but lowest CV F1. It was not chosen because selecting on test scores would bias the estimate.
- **Random Forest:** no advantage over the others and the largest train/test gap.

The test F1 values differ by less than 0.01, so the models are practically close.

## Comparison with the earlier team baseline
The existing Logistic Regression baseline was reproduced: accuracy 0.8597, F1 0.8599. It used `Gender`. The final model scores slightly lower (F1 0.8521) without `Gender`, a protected attribute that the Flask form does not collect.

## Decision threshold (out-of-fold training predictions)
| Threshold | Precision | Recall | F1 |
|---|---|---|---|
| 0.3 | 0.781 | 0.929 | 0.849 |
| 0.4 | 0.816 | 0.895 | 0.854 |
| 0.5 | 0.848 | 0.856 | 0.852 |
| 0.6 | 0.876 | 0.806 | 0.840 |
| 0.7 | 0.904 | 0.741 | 0.815 |

The saved model uses 0.5. A lower threshold finds more absentees but raises more false alarms; HR should decide this.

## Group performance check (test set)
| Group | Value | Rows | Actual Yes rate | Recall | False positive rate |
|---|---|---|---|---|---|
| Age band | 18-29 | 147 | 0.007 | 0.000 | 0.000 |
| Age band | 30-39 | 509 | 0.120 | 0.098 | 0.020 |
| Age band | 40-49 | 604 | 0.649 | 0.852 | 0.552 |
| Age band | 50-59 | 325 | 0.963 | 1.000 | 0.667 |
| Age band | 60+ | 67 | 1.000 | 1.000 | n/a |
| Age band | <18 (invalid) | 16 | 0.000 | 0.000 | 0.125 |
| Gender | F | 810 | 0.532 | 0.824 | 0.132 |
| Gender | M | 858 | 0.470 | 0.906 | 0.189 |
| Health | Fair | 538 | 0.526 | 0.876 | 0.314 |
| Health | Good | 653 | 0.216 | 0.532 | 0.041 |
| Health | Poor | 477 | 0.860 | 0.968 | 0.522 |

## Limitations

1. **The model depends mainly on Age.** Permutation importance (drop in test F1): Age 0.255, Health_Condition 0.010, Years_at_Company 0.002, Monthly_Income 0.001. Recall for employees under 30 is 0.000 and for ages 30-39 is 0.098, while almost everyone aged 50+ is predicted "Yes". Using this to make decisions about individuals risks age discrimination.
2. **Data provenance is unknown.** The target is split exactly 50/50, which suggests balancing or synthetic generation. It is not documented over what period "Absenteeism" was measured.
3. **Possible leakage to confirm:** it must be checked that `Previous_Absence_Count` does not include the absences that define the target.
4. **Data quality:** 69 ages below 18 (minimum 4) were treated as missing. The correct values are unknown.
5. Health data is sensitive. Its use needs consent and a stated purpose.
6. The model should only support supportive HR planning, with human review. It should not be used for hiring, discipline or dismissal.

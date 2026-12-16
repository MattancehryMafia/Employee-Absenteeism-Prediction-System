# Model Evaluation Checklist (SCRUM-12)

Status: PASS, PARTIAL, FAIL or NOT DONE, based on the work in tasks 2 and 3.

| # | Checklist item | Purpose | Expected validation | Status | Remarks |
|---|---|---|---|---|---|
| 1 | Dataset validation | Make sure the data is usable | Shape, types, missing values, duplicates checked | PASS | 8,336 x 15; no missing or duplicates |
| 2 | Unusual values | Find impossible data | Ranges checked and handling documented | PARTIAL | 69 ages below 18 imputed; source should be asked to correct them |
| 3 | Data provenance | Know what the data represents | Source and target period documented | FAIL | Not documented in any provided file |
| 4 | Target verification | Predict the right thing | Absenteeism has only Yes/No, mapped to 1/0 | PASS | 4,168 each |
| 5 | Train-test split | Unbiased final estimate | 80/20 split before fitting preprocessing | PASS | 6,668 / 1,668 |
| 6 | Stratified sampling | Keep class ratio | Both splits about 50% Yes | PASS | stratify=target |
| 7 | Identifier and PII removal | Privacy, no memorising | No ID or name in features | PASS | City and Gender also removed |
| 8 | Sensitive features | Fairness | Use reviewed and group results checked | FAIL | Large differences in recall and false positive rate by age; see report |
| 9 | Leakage: preprocessing | Test data must not influence training | Fitted on training rows / inside CV folds | PASS | scikit-learn Pipeline |
| 10 | Leakage: features | No feature built from the target | Timing of every feature confirmed | PARTIAL | Previous_Absence_Count needs confirmation |
| 11 | Preprocessing validation | Correct transformed data | Assertions on finiteness, scaling, encoding | PASS | See preprocessing notebook |
| 12 | Model training | Compare suitable algorithms | LR, Decision Tree, Random Forest, Gradient Boosting | PASS | Plus dummy reference |
| 13 | Hyperparameter tuning | Fair tuning | Training data and CV only | PASS | GridSearchCV |
| 14 | Cross-validation | Stability | Stratified 5-fold, mean and std | PASS | See report |
| 15 | Accuracy | Overall correctness | Reported for train, CV, test | PASS | Final test 0.8501 |
| 16 | Precision | Cost of false alarms | Reported for Yes class | PASS | Final test 0.8411 |
| 17 | Recall | Absentees found | Reported for Yes class | PASS | Final test 0.8633 |
| 18 | F1-score | Precision/recall balance | Reported for Yes class | PASS | Final test 0.8521 |
| 19 | Confusion matrix | See error types | One per model on the same test set | PASS | confusion_matrix.png |
| 20 | ROC-AUC | Ranking quality | From predicted probabilities | PASS | Final test 0.9389 |
| 21 | Classification report | Per-class detail | Printed per model | PASS | model_evaluation.ipynb |
| 22 | Train vs test | Generalisation | Both reported | PASS | Final F1 gap 0.0075 |
| 23 | Overfitting / underfitting | Detect poor fit | Gap below 0.05 and well above chance (project rule) | PASS | Chance F1 0.493 |
| 24 | Model comparison | Evidence for choice | Same split and folds for all | PASS | model_comparison_results.csv |
| 25 | Interpretability | Explain predictions | Feature importance reviewed | PASS | Age dominates |
| 26 | Final model selection | Documented rule | Rule based on CV F1 and recall | PASS | Gradient Boosting |
| 27 | Reproducibility | Same result on rerun | Fixed random_state, versions listed | PASS | requirements.txt |
| 28 | Model saving | Reuse without retraining | Reload gives identical predictions | PASS | best_model.pkl |
| 29 | Input validation | Reject bad input | Ranges and categories checked | PASS | predictor.py |
| 30 | Flask integration | Working web prediction | app.py and form use the model | NOT DONE | SCRUM-22 and SCRUM-25; app.py still has placeholder logic |

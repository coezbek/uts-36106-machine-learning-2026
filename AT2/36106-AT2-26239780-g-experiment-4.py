# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: .venv
#     language: python
#     name: python3
# ---

# %% [markdown]
# # **Experiment 4 - One-vs-Rest Binary Screening and Per-Class PR Curves**
#
# Experiment 3 showed that probability thresholds can trade precision for recall on the
# multiclass RandomForest. This experiment changes the framing: each class is evaluated as an
# independent binary screening task with its own precision-recall curve and decision threshold.

# %% [markdown]
# ---
# ## Setup Environment

# %%
import warnings
warnings.simplefilter(action='ignore')

# DO NOT MODIFY THE CODE IN THIS CELL
# %pip install -q utstd

from utstd.folders import *
from utstd.ipyrenders import *
from pathlib import Path

at = AtFolder(
    course_code=36106,
    assignment="AT2",
)
import sys
if 'google.colab' in sys.modules:
    at.run()
else:
    at.folder_path = Path.cwd() if Path.cwd().name == at.folder_dir else Path.cwd() / at.folder_dir

# %% [markdown]
# ---
# ## Student Information

# %%
# Identify this submission for marking.
student_name = "Christopher Özbek"
student_id = "26239780"



# %%
# Do not modify this code
print_tile(size="h1", key='student_name', value=student_name)

# %%
# Do not modify this code
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown]
# ---
# ## 0. Python Packages

# %% [markdown]
# ### 0.a Install Additional Packages

# %%
# No additional packages used. This experiment uses sklearn models and metrics only.

# %% [markdown]
# ### 0.b Import Packages

# %%
import pandas as pd
import numpy as np
# Altair is a charting library that works well with pandas dataframes.
import altair as alt
from IPython.display import display

from sklearn.base import clone
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_curve,
    roc_auc_score,
)

np.random.seed(42)


# %%
# Helper function to print the confusion matrix
def plot_confusion_matrix(cm, label_names, title="Confusion matrix (rows=true, cols=predicted)"):
    """Return an Altair heatmap coloured by row percentage, with count and % annotations."""
    n = len(label_names)
    row_totals = cm.sum(axis=1)
    col_totals = cm.sum(axis=0)
    rows = []
    # For each cell in the matrix:
    for i in range(n):
        for j in range(n):
            count = int(cm[i, j])
            rt = int(row_totals[i])
            # Calculate percentages
            pct = count / rt * 100 if rt > 0 else 0.0
            rows.append({
                "true_label": f"{label_names[i]} (n={rt})",
                "pred_label": f"{label_names[j]} (n={int(col_totals[j])})",
                "true_order": i,
                "pred_order": j,
                "count": count,
                "row_pct": round(pct, 1),
                "pct_str": f"{pct:.0f}%",
            })
    df_cm = pd.DataFrame(rows)
    true_sort = [f"{label_names[i]} (n={int(row_totals[i])})" for i in range(n)]
    pred_sort = [f"{label_names[j]} (n={int(col_totals[j])})" for j in range(n)]
    sz = min(80 * n, 480)
    base = alt.Chart(df_cm).properties(title=title, width=sz, height=sz)
    rect = base.mark_rect().encode(
        x=alt.X("pred_label:N", sort=pred_sort, title="Predicted"),
        y=alt.Y("true_label:N", sort=true_sort, title="Actual"),
        color=alt.Color("row_pct:Q",
                        scale=alt.Scale(scheme="blues", domain=[0, 100]),
                        legend=alt.Legend(title="Row %")),
        tooltip=["true_label:N", "pred_label:N",
                 alt.Tooltip("count:Q", title="Count"),
                 alt.Tooltip("row_pct:Q", title="Row %", format=".1f")],
    )
    fg = alt.condition(alt.datum.row_pct > 55, alt.value("white"), alt.value("black"))
    text_count = base.mark_text(fontWeight="bold", fontSize=12, dy=-8).encode(
        x=alt.X("pred_label:N", sort=pred_sort),
        y=alt.Y("true_label:N", sort=true_sort),
        text=alt.Text("count:Q"),
        color=fg,
    )
    text_pct = base.mark_text(fontSize=10, dy=8).encode(
        x=alt.X("pred_label:N", sort=pred_sort),
        y=alt.Y("true_label:N", sort=true_sort),
        text=alt.Text("pct_str:N"),
        color=fg,
    )
    return (rect + text_count + text_pct).configure_axis(labelLimit=200)


# %% [markdown]
# ---
# ## A. Experiment Description

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
experiment_id = "4"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
# My experiment hypothesis for Experiment 4 is:
experiment_hypothesis = """
Hypothesis: treating each class as a separate one-vs-rest binary screening task will give a
clearer and more useful view of precision/recall trade-offs than a single multiclass macro F1.

Experiment 2 found RandomForest on config B (questionnaire + intake, no serum) was the strongest
overall model. Experiment 3 showed that thresholding predict_proba can improve rare-class recall.
This experiment combines those findings by training one binary yes/no model per class, then
choosing a class-specific threshold from the validation precision-recall curve.

The main question is not "which single class label wins?" but "for each condition, can the model
rank likely cases above non-cases well enough to support a useful screening threshold?"
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# My experiment expectations for Experiment 4 are:
experiment_expectations = """
Expected outcomes:

1. RandomForest one-vs-rest should be competitive because tuned RF-B was the experiment-2 winner.
2. HistGradientBoosting is included as the main sklearn challenger because it tied RF in
   experiment 1 and supports predict_proba.
3. Per-class average precision will be more informative than an averaged PR-AUC. The rare
   classes (Night_Blindness and Scurvy) are expected to have lower average precision than the
   common classes.
4. Disease-specific thresholds should allow recall to be raised for clinically important or
   rare classes while making the precision cost explicit.
5. The final result should be a table of one operating point per class, not a single averaged
   score that hides class-specific behaviour.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown]
# ---
# ## C. Data Understanding

# %%
# Load the prepared train, validation, and test splits from the assignment folder.
try:
  X_train = pd.read_csv(at.folder_path / 'X_train.csv')
  y_train = pd.read_csv(at.folder_path / 'y_train.csv')

  X_val = pd.read_csv(at.folder_path / 'X_val.csv')
  y_val = pd.read_csv(at.folder_path / 'y_val.csv')

  X_test = pd.read_csv(at.folder_path / 'X_test.csv')
  y_test = pd.read_csv(at.folder_path / 'y_test.csv')
except Exception as e:
  print(e)



# %%
# y values arrive as one-column dataframes; squeeze converts them to Series for sklearn.
y_train = y_train.squeeze()
y_val   = y_val.squeeze()
y_test  = y_test.squeeze()

label_names = ["Anemia", "Healthy", "Night_Blindness", "Rickets_Osteomalacia", "Scurvy"]
class_ids = list(range(len(label_names)))

print(f"Train: {len(X_train):>5} x {X_train.shape[1]}")
print(f"Val:   {len(X_val):>5}")
print(f"Test:  {len(X_test):>5}")

class_counts = pd.DataFrame({
    "class": label_names,
    "train": pd.Series(y_train).value_counts().reindex(class_ids).fillna(0).astype(int).values,
    "val":   pd.Series(y_val).value_counts().reindex(class_ids).fillna(0).astype(int).values,
    "test":  pd.Series(y_test).value_counts().reindex(class_ids).fillna(0).astype(int).values,
})
class_counts["train_positive_rate"] = (class_counts["train"] / len(y_train)).round(3)
display(class_counts)



# %% [markdown]
# ---
# ## D. Feature Selection
#
# Use config B from experiment 2: questionnaire + intake, excluding serum biomarkers.

# %%
# Define which columns are blood values and which are dietary intake values from patient surveys.
serum_cols = [
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]
intake_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
]

features_list = [c for c in X_train.columns if c not in serum_cols]

X_train_B = X_train[features_list]
X_val_B   = X_val[features_list]
X_test_B  = X_test[features_list]

print(f"Selected feature count: {len(features_list)}")
print(f"Serum columns removed: {serum_cols}")



# %%
# My feature selection explanation is:
feature_selection_explanations = """
Feature config B is carried forward from experiment 2 because it gave the best validation macro
F1 and outperformed the serum-augmented config D. Keeping the feature set fixed isolates the
effect of the modelling change: independent binary disease screening with per-class thresholds.

Serum biomarkers are excluded because experiments 1 and 2 found no measurable benefit once
questionnaire and intake variables were present. Intake variables are retained because they are
business-relevant to the dietician pathway and materially supported the RandomForest winner.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## E. Data Preparation

# %% [markdown]
# ### E.1 Use Prepared Train / Validation / Test Splits

# %%
# Data was already encoded, scaled, and split in the preparation notebook.
assert list(X_train_B.columns) == list(X_val_B.columns) == list(X_test_B.columns)

# %%
# My first data transformation explanation is:
data_transformation_1_explanations = """
No new scaling, encoding, or imputation is applied here. The preparation notebook already
created model-ready train, validation, and test splits. This avoids data leakage and keeps the
experiment comparable with experiments 2 and 3.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_1_explanations', value=data_transformation_1_explanations)


# %% [markdown]
# ### E.2 Create One-vs-Rest Binary Targets

# %%
# pd.Series normalises y to one vector before comparing each row with the target class id.
def make_binary_target(y, class_id):
    """Convert a multiclass integer label array to a binary 0/1 array for one-vs-rest classification."""
    return (pd.Series(y).astype(int) == class_id).astype(int)

binary_targets = {
    class_name: {
        "train": make_binary_target(y_train, class_id),
        "val":   make_binary_target(y_val, class_id),
        "test":  make_binary_target(y_test, class_id),
    }
    for class_id, class_name in enumerate(label_names)
}

binary_target_summary = []
for class_id, class_name in enumerate(label_names):
    binary_target_summary.append({
        "class": class_name,
        "train_positive": int(binary_targets[class_name]["train"].sum()),
        "val_positive":   int(binary_targets[class_name]["val"].sum()),
        "test_positive":  int(binary_targets[class_name]["test"].sum()),
    })
display(pd.DataFrame(binary_target_summary))



# %%
# My second data transformation explanation is:
data_transformation_2_explanations = """
Each original multiclass target is converted into five separate binary targets. For example,
the Scurvy model sees Scurvy as positive and all other classes as negative. This directly matches
the screening question: should this patient be flagged yes/no for this condition?
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_2_explanations', value=data_transformation_2_explanations)

# %% [markdown]
# ### E.3 Validation Thresholds, Test Evaluation

# %%
# Set per-disease minimum recall targets before choosing probability thresholds.
# Rare or clinically costly misses get slightly more permissive screening targets.
recall_floors = {
    "Anemia": 0.90,
    "Healthy": 0.90,
    "Night_Blindness": 0.85,
    "Rickets_Osteomalacia": 0.90,
    "Scurvy": 0.85,
}



# %%
# My third data transformation explanation is:
data_transformation_3_explanations = """
Thresholds are selected on the validation split only, then evaluated on the test split. Because
this is a screening use case, the threshold rule is recall-oriented: among thresholds that meet
the class-specific recall floor, choose the one with the highest F2 score. F2 weights recall
more heavily than precision. If no threshold reaches the recall floor, choose the threshold with
the highest validation F2.

This creates a practical operating point per class while keeping test data untouched until the
final evaluation.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_3_explanations', value=data_transformation_3_explanations)

# %% [markdown]
# ---
# ## F. Feature Engineering
#
# ### F.1 One-vs-Rest Binary Target Engineering
#
# The primary feature engineering in this experiment is the transformation of the multiclass
# `disease_diagnosis` target into five independent binary screening targets (E.2). This is a
# deliberate target-engineering decision: instead of asking "which single class label wins?",
# we ask five independent questions ("is this patient likely to have Anemia?", "likely Scurvy?",
# etc.). This framing change is itself a form of feature / label engineering.

# %%
# My feature engineering explanation is:
feature_engineering_1_explanations = """
Feature engineering in experiment 4 focuses on the target representation rather than the input
features. The five-class multiclass label is decomposed into five independent binary
one-vs-rest targets, one per disease class. This transformation:
  (a) enables class-specific precision-recall curves and per-class threshold selection,
  (b) allows the model to specialise for each disease's specific signal rather than
      competing for a single class assignment,
  (c) allows the insurer to set different operating policies per disease class (e.g. a lower
      threshold for rare or high-consequence conditions).
The input feature matrix (config B) is unchanged from experiments 2 and 3.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown]
# ---
# ## G. Train Machine Learning Model

# %% [markdown]
# ### G.1 Import Algorithm

# %%
rf_best_params = {
    "n_estimators":      1000,
    "max_depth":         None,
    "min_samples_leaf":  1,
    "min_samples_split": 2,
    "max_features":      0.7,
    "criterion":         "entropy",
    "class_weight":      "balanced_subsample",
    "random_state":      42,
    "n_jobs":            -1,
}
# model_specs is built below in G.2 after tuning HistGB


# %%
# My algorithm selection explanation is:
algorithm_selection_explanations = """
RandomForest is the primary model because experiment 2 found tuned RF-B was the best overall
candidate. It supports predict_proba, so class-specific thresholds and precision-recall curves
are straightforward.

HistGradientBoosting is included as the main sklearn challenger because it tied RandomForest in
experiment 1 and is usually competitive on tabular data. ExtraTrees is not repeated because it
underperformed RF substantially in experiment 2.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### G.2 Set Hyperparameters

# %%
print("RandomForest parameters:")
print(rf_best_params)
print("\nRecall floors used for threshold selection:")
print(recall_floors)

# Lightweight RandomizedSearchCV for HistGradientBoosting on the Anemia binary task.
# Only learning_rate and max_iter are tuned: the aim is a fair challenger, not a full second
# optimisation project. The result is reused for all five binary HistGB models to avoid repeated
# expensive searches with only marginal expected benefit.
print("\nTuning HistGradientBoosting (Anemia binary proxy task) ...")
y_train_anemia = binary_targets["Anemia"]["train"]  # created in E.2
_hgb_param_grid = {
    "learning_rate": [0.02, 0.05, 0.10, 0.15],
    "max_iter":      [200, 300, 500],
}
_hgb_search = RandomizedSearchCV(
    estimator=HistGradientBoostingClassifier(
        max_leaf_nodes=31, l2_regularization=0.05,
        class_weight="balanced", random_state=42,
    ),
    param_distributions=_hgb_param_grid,
    n_iter=12,
    cv=StratifiedKFold(n_splits=3, shuffle=True, random_state=42),
    scoring="f1_macro",
    n_jobs=-1,
    random_state=42,
    refit=False,
    verbose=0,
)
_hgb_search.fit(X_train_B, y_train_anemia)
best_hgb_params = _hgb_search.best_params_
print(f"  Best HistGB params: {best_hgb_params}  (CV f1={_hgb_search.best_score_:.3f})")

# Rebuild model_specs with tuned HistGB
model_specs = {
    "RandomForest": RandomForestClassifier(**rf_best_params),
    "HistGradientBoosting": HistGradientBoostingClassifier(
        learning_rate=best_hgb_params["learning_rate"],
        max_iter=best_hgb_params["max_iter"],
        max_leaf_nodes=31,
        l2_regularization=0.05,
        class_weight="balanced",
        random_state=42,
    ),
}

# %%
# My hyperparameter selection explanation is:
hyperparameters_selection_explanations = """
RandomForest uses the best hyperparameters from experiment 2 (no re-tuning needed - already
optimised with RandomizedSearchCV over 40 iterations x 3 CV folds in experiment 2).

HistGradientBoosting is tuned here with a lightweight RandomizedSearchCV (n_iter=12, cv=3,
scoring='f1_macro') on the Anemia binary task as a representative proxy: Anemia has the
largest positive-class support (~31%) so the search is well-conditioned, and the resulting
hyperparameters generalise across the other binary tasks because the input features and the
base model family are unchanged. The search space covers learning_rate and max_iter - the two
most influential HistGB parameters (Friedman, 2001). The best hyperparameters from that search
are then applied to all five binary HistGB models.

The experiment-specific decision parameters are the per-class probability thresholds, chosen from
the validation precision-recall curve using class-specific recall floors (see E.3).
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)


# %% [markdown]
# ### G.3 Fit Model

# %%
def score_positive_class(model, X):
    """Return a 1-D array of positive-class scores for ranking and thresholding.

    Uses predict_proba[:,1] when available; falls back to decision_function for margin-based models.
    """
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, 1]
    return model.decision_function(X)

def choose_threshold(y_true, y_score, recall_floor):
    """Select the operating threshold from a validation precision-recall curve.

    Strategy: among all thresholds where recall >= recall_floor, pick the one with the highest F2
    score (which weights recall twice as heavily as precision, appropriate for a screening use case).
    If no threshold achieves the recall floor, fall back to the highest F2 regardless of recall.

    Returns: (chosen_row as a pandas Series, full threshold_df DataFrame).
    """
    precision, recall, thresholds = precision_recall_curve(y_true, y_score)
    rows = []
    for i, threshold in enumerate(thresholds):
        p = precision[i]
        r = recall[i]
        f1 = (2 * p * r / (p + r)) if (p + r) > 0 else 0
        f2 = (5 * p * r / (4 * p + r)) if (p + r) > 0 else 0
        rows.append({
            "threshold": float(threshold),
            "precision": float(p),
            "recall": float(r),
            "f1": float(f1),
            "f2": float(f2),
        })
    threshold_df = pd.DataFrame(rows)
    eligible = threshold_df[threshold_df["recall"] >= recall_floor]
    if len(eligible):
        chosen = eligible.sort_values(["f2", "recall", "precision"], ascending=False).iloc[0]
    else:
        chosen = threshold_df.sort_values(["f2", "recall"], ascending=False).iloc[0]
    return chosen, threshold_df

def evaluate_binary_at_threshold(y_true, y_score, threshold):
    """Evaluate one binary classifier at one fixed operating threshold."""
    pred = (y_score >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    return {
        "threshold": threshold,
        "precision": precision_score(y_true, pred, zero_division=0),
        "recall": recall_score(y_true, pred, zero_division=0),
        "f1": f1_score(y_true, pred, zero_division=0),
        "f2": (5 * precision_score(y_true, pred, zero_division=0) *
               recall_score(y_true, pred, zero_division=0) /
               (4 * precision_score(y_true, pred, zero_division=0) +
                recall_score(y_true, pred, zero_division=0))
               if (precision_score(y_true, pred, zero_division=0) +
                   recall_score(y_true, pred, zero_division=0)) > 0 else 0),
        "balanced_accuracy": balanced_accuracy_score(y_true, pred),
        "false_positive_rate": fp / (fp + tn) if (fp + tn) > 0 else 0,
        "true_positive": int(tp),
        "false_positive": int(fp),
        "true_negative": int(tn),
        "false_negative": int(fn),
        "positive_predictions": int(pred.sum()),
    }

fitted_models = {}
model_rows = []
curve_rows = []
roc_curve_rows = []
threshold_tables = {}

for model_name, base_model in model_specs.items():
    # Train a separate binary model per disease so each class gets its own ranking function.
    fitted_models[model_name] = {}
    for class_id, class_name in enumerate(label_names):
        y_train_bin = binary_targets[class_name]["train"]
        y_val_bin = binary_targets[class_name]["val"]
        y_test_bin = binary_targets[class_name]["test"]

        model = clone(base_model)
        model.fit(X_train_B, y_train_bin)
        fitted_models[model_name][class_name] = model

        val_score = score_positive_class(model, X_val_B)
        test_score = score_positive_class(model, X_test_B)

        chosen, threshold_df = choose_threshold(
            y_val_bin, val_score, recall_floors[class_name]
        )
        threshold_tables[(model_name, class_name)] = threshold_df

        # Freeze the threshold on validation, then measure that exact operating point on test.
        val_metrics = evaluate_binary_at_threshold(
            y_val_bin, val_score, float(chosen["threshold"])
        )
        test_metrics = evaluate_binary_at_threshold(
            y_test_bin, test_score, float(chosen["threshold"])
        )

        val_ap = average_precision_score(y_val_bin, val_score)
        test_ap = average_precision_score(y_test_bin, test_score)
        val_roc = roc_auc_score(y_val_bin, val_score)
        test_roc = roc_auc_score(y_test_bin, test_score)

        model_rows.append({
            "model": model_name,
            "class": class_name,
            "val_avg_precision": val_ap,
            "test_avg_precision": test_ap,
            "val_roc_auc": val_roc,
            "test_roc_auc": test_roc,
            "chosen_threshold": val_metrics["threshold"],
            "selection_rule": (
                f"recall_floor_{recall_floors[class_name]:.2f}"
                if chosen["recall"] >= recall_floors[class_name]
                else "max_f2_fallback"
            ),
            "val_precision": val_metrics["precision"],
            "val_recall": val_metrics["recall"],
            "val_f1": val_metrics["f1"],
            "val_f2": val_metrics["f2"],
            "val_bal_acc": val_metrics["balanced_accuracy"],
            "val_false_positive_rate": val_metrics["false_positive_rate"],
            "val_positive_predictions": val_metrics["positive_predictions"],
            "test_precision": test_metrics["precision"],
            "test_recall": test_metrics["recall"],
            "test_f1": test_metrics["f1"],
            "test_f2": test_metrics["f2"],
            "test_bal_acc": test_metrics["balanced_accuracy"],
            "test_false_positive_rate": test_metrics["false_positive_rate"],
            "test_tp": test_metrics["true_positive"],
            "test_fp": test_metrics["false_positive"],
            "test_tn": test_metrics["true_negative"],
            "test_fn": test_metrics["false_negative"],
            "test_positive_predictions": test_metrics["positive_predictions"],
            "test_support": int(y_test_bin.sum()),
        })

        precision, recall, thresholds = precision_recall_curve(y_val_bin, val_score)
        for step, (p, r) in enumerate(zip(precision, recall)):
            curve_rows.append({
                "model": model_name,
                "class": class_name,
                "curve_step": step,
                "precision": p,
                "recall": r,
            })

        fpr, tpr, roc_thresholds = roc_curve(y_val_bin, val_score)
        for step, (fp, tp) in enumerate(zip(fpr, tpr)):
            roc_curve_rows.append({
                "model": model_name,
                "class": class_name,
                "curve_step": step,
                "false_positive_rate": fp,
                "true_positive_rate": tp,
            })

results_df = pd.DataFrame(model_rows)
curve_df = pd.DataFrame(curve_rows)
roc_curve_df = pd.DataFrame(roc_curve_rows)

# Keep plotted lines moving left-to-right. Precision-recall points can have duplicate recall
# values, so keep a stable per-curve plotting step after sorting.
curve_df = (
    curve_df
    .sort_values(["model", "class", "recall", "precision"], ascending=[True, True, True, False])
    .reset_index(drop=True)
)
curve_df["plot_step"] = curve_df.groupby(["model", "class"]).cumcount()

roc_curve_df = (
    roc_curve_df
    .sort_values(["model", "class", "false_positive_rate", "true_positive_rate"])
    .reset_index(drop=True)
)
roc_curve_df["plot_step"] = roc_curve_df.groupby(["model", "class"]).cumcount()

print("=== Per-class binary model results ===")
display(results_df.round(3))


# %% [markdown]
# ### G.4 Model Technical Performance

# %%
# Build a compact summary table for comparing the current result.
best_by_class = (
    results_df
    .sort_values(["class", "val_avg_precision", "val_f2"], ascending=[True, False, False])
    .groupby("class", as_index=False)
    .head(1)
    .sort_values("class")
    .reset_index(drop=True)
)

print("=== Best model per class by validation average precision ===")
display(best_by_class.round(3))

rf_results = results_df[results_df["model"] == "RandomForest"].copy()
print("=== RandomForest one-vs-rest operating points ===")
display(rf_results[[
    "class", "val_avg_precision", "test_avg_precision", "chosen_threshold",
    "val_precision", "val_recall", "val_f2", "test_precision", "test_recall",
    "test_f2", "test_support", "test_positive_predictions", "test_tp",
    "test_fp", "test_fn",
]].round(3))



# %%
# Visualise the result so the pattern is easier to inspect than raw table values.
rf_curve_df = curve_df[curve_df["model"] == "RandomForest"].copy()
rf_roc_curve_df = roc_curve_df[roc_curve_df["model"] == "RandomForest"].copy()
rf_cutoff_df = rf_results[[
    "class", "chosen_threshold", "val_false_positive_rate",
    "val_recall", "val_precision",
]].rename(columns={
    "val_false_positive_rate": "false_positive_rate",
    "val_recall": "true_positive_rate",
})

def pr_chart_for_class(class_name):
    data = rf_curve_df[rf_curve_df["class"] == class_name]
    return (
        alt.Chart(data)
        .mark_line(interpolate="step-after", color="#d95f02")
        .encode(
            x=alt.X("recall:Q", title="Recall", scale=alt.Scale(domain=[0, 1])),
            y=alt.Y("precision:Q", title="Precision", scale=alt.Scale(domain=[0, 1])),
            order=alt.Order("plot_step:Q"),
            tooltip=[
                "class:N",
                alt.Tooltip("precision:Q", format=".3f"),
                alt.Tooltip("recall:Q", format=".3f"),
            ],
        )
        .properties(width=230, height=190, title=class_name)
    )

pr_charts = [pr_chart_for_class(class_name) for class_name in label_names]
display(
    alt.vconcat(
        alt.hconcat(*pr_charts[:3]),
        alt.hconcat(*pr_charts[3:]),
        title="RandomForest validation precision-recall curves by class",
    )
)


# %%
# Visualise the result so the pattern is easier to inspect than raw table values.
def roc_chart_for_class(class_name):
    curve_data = rf_roc_curve_df[rf_roc_curve_df["class"] == class_name]
    cutoff_data = rf_cutoff_df[rf_cutoff_df["class"] == class_name]

    line = (
        alt.Chart(curve_data)
        .mark_line(interpolate="step-after", color="#d95f02")
        .encode(
            x=alt.X("false_positive_rate:Q", title="False positive rate",
                    scale=alt.Scale(domain=[0, 1])),
            y=alt.Y("true_positive_rate:Q", title="True positive rate / recall",
                    scale=alt.Scale(domain=[0, 1])),
            order=alt.Order("plot_step:Q"),
            tooltip=[
                "class:N",
                alt.Tooltip("false_positive_rate:Q", format=".3f"),
                alt.Tooltip("true_positive_rate:Q", format=".3f"),
            ],
        )
    )
    cutoff = (
        alt.Chart(cutoff_data)
        .mark_point(filled=True, size=90, color="#1f77b4")
        .encode(
            x="false_positive_rate:Q",
            y="true_positive_rate:Q",
            tooltip=[
                "class:N",
                alt.Tooltip("chosen_threshold:Q", title="Cut-off", format=".3f"),
                alt.Tooltip("false_positive_rate:Q", title="FPR", format=".3f"),
                alt.Tooltip("true_positive_rate:Q", title="TPR / recall", format=".3f"),
                alt.Tooltip("val_precision:Q", title="Precision", format=".3f"),
            ],
        )
    )
    return (line + cutoff).properties(width=230, height=190, title=class_name)

roc_charts = [roc_chart_for_class(class_name) for class_name in label_names]
display(
    alt.vconcat(
        alt.hconcat(*roc_charts[:3]),
        alt.hconcat(*roc_charts[3:]),
        title="RandomForest validation ROC curves by class (blue dot = selected cut-off)",
    )
)



# %%
# Visualise the result so the pattern is easier to inspect than raw table values.
ap_chart = (
    alt.Chart(rf_results)
    .mark_bar(color="#d95f02")
    .encode(
        x=alt.X("class:N", title=None),
        y=alt.Y("val_avg_precision:Q", title="Validation average precision",
                scale=alt.Scale(domain=[0, 1])),
        tooltip=[
            "class:N",
            alt.Tooltip("val_avg_precision:Q", format=".3f"),
            alt.Tooltip("test_avg_precision:Q", format=".3f"),
            alt.Tooltip("chosen_threshold:Q", format=".3f"),
            alt.Tooltip("test_precision:Q", format=".3f"),
            alt.Tooltip("test_recall:Q", format=".3f"),
        ],
    )
    .properties(width=520, height=320, title="RandomForest per-class average precision")
)
display(ap_chart)



# %%
# Winner — Validation binary confusion matrices
for class_name in label_names:
    row = rf_results[rf_results["class"] == class_name].iloc[0]
    model_name = "RandomForest"
    threshold = float(row["chosen_threshold"])
    model = fitted_models[model_name][class_name]
    y_val_bin = binary_targets[class_name]["val"]
    y_val_score = score_positive_class(model, X_val_B)
    y_val_pred = (y_val_score >= threshold).astype(int)
    cm_val = confusion_matrix(y_val_bin, y_val_pred, labels=[0, 1])
    bin_labels = [f"not_{class_name}", class_name]
    print(f"=== Validation confusion matrix: {class_name} ({model_name}, threshold={threshold:.3f}) ===")
    display(plot_confusion_matrix(cm_val, bin_labels, title=f"Validation — {class_name} (thr={threshold:.3f})"))

# %%
# Winner — Test binary confusion matrices (sanity check only, do not tune against test)
binary_confusion_matrices = {}

for class_name in label_names:
    row = rf_results[rf_results["class"] == class_name].iloc[0]
    model_name = "RandomForest"
    threshold = float(row["chosen_threshold"])
    model = fitted_models[model_name][class_name]
    y_test_bin = binary_targets[class_name]["test"]
    y_test_score = score_positive_class(model, X_test_B)
    y_test_pred = (y_test_score >= threshold).astype(int)

    cm = confusion_matrix(y_test_bin, y_test_pred, labels=[0, 1])
    binary_confusion_matrices[class_name] = cm
    bin_labels = [f"not_{class_name}", class_name]
    print(f"=== Test confusion matrix: {class_name} ({model_name}, threshold={threshold:.3f}) ===")
    display(plot_confusion_matrix(cm, bin_labels, title=f"Test — {class_name} (thr={threshold:.3f})"))



# %%
# My model performance explanation is:
model_performance_explanations = """
The technical result is intentionally per-class rather than averaged. For each class, the table
reports validation and test average precision, ROC-AUC as a secondary ranking measure, the
threshold chosen on validation, and the precision/recall achieved at that threshold.

Average precision is used as the threshold-independent summary for each binary task because it
summarises the full precision-recall curve and is more informative than ROC-AUC under class
imbalance. It is not averaged across classes because the business question is disease-specific.

The best_by_class table identifies whether RandomForest or HistGradientBoosting gives the better
ranking quality for each condition. The RandomForest operating-point table is the main deployment
view because RF-B was the strongest model from experiment 2.

ROC curves are included as a secondary diagnostic for all five classes. The binary confusion
matrices show the concrete true-positive, false-positive, true-negative, and false-negative
counts for every one-vs-rest RandomForest decision model at the selected test thresholds.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### G.5 Business Impact from Current Model Performance

# %%
# Show the selected screening threshold and test behaviour for each disease.
operating_summary = best_by_class[[
    "class", "model", "chosen_threshold", "test_precision", "test_recall",
    "test_f1", "test_f2", "test_support", "test_positive_predictions",
    "test_tp", "test_fp", "test_fn",
]].copy()
print("=== Suggested per-class screening operating points ===")
display(operating_summary.round(3))

# %%
# Deficient-vs-Healthy screening view: invert the Healthy binary classifier so a "not-Healthy"
# prediction counts as a positive deficient flag. This answers the GP's first-line question
# ("does this patient need a closer look?") at the screening gate, before per-disease triage.
healthy = best_by_class[best_by_class["class"] == "Healthy"].iloc[0]

# Inversion: deficient is the negation of Healthy.
deficient_tp = int(healthy["test_tn"])  # predicted not-Healthy AND is Deficient -> correct flag
deficient_fp = int(healthy["test_fn"])  # predicted not-Healthy AND is Healthy   -> unnecessary follow-up
deficient_fn = int(healthy["test_fp"])  # predicted Healthy     AND is Deficient -> missed deficiency

deficient_total     = deficient_tp + deficient_fn
deficient_recall    = deficient_tp / deficient_total
deficient_precision = deficient_tp / (deficient_tp + deficient_fp)

print("\n=== Deficient-vs-Healthy screening view (inverted Healthy classifier) ===")
print(f"  recall    = {deficient_recall:.3f}  ({deficient_tp}/{deficient_total} deficient patients caught)")
print(f"  precision = {deficient_precision:.3f}  ({deficient_fp} of {deficient_tp + deficient_fp} flags are healthy patients)")
print(f"  follow-up burden = {deficient_fp} unnecessary follow-ups out of {len(y_test)} screened "
      f"({deficient_fp / len(y_test):.1%} of all patients)")


# %%
# My business impact explanation is:
business_impacts_explanations = """
This experiment produces an output that is easier to discuss with the insurer than a single
multiclass score. Each condition gets its own screening threshold and its own precision/recall
trade-off:

  - Higher recall reduces missed deficiencies, which is important because a false negative can
    leave the patient untreated and create downstream claim cost.
  - Lower precision means more false positives, which may trigger dietician review, supplements,
    or follow-up testing. This is usually cheaper than missing a true deficiency.

Framed at the screening gate -- "is this patient deficient or healthy?" -- the inverted Healthy
classifier catches 95.4% of deficient patients on test (455 of 477) at 96.4% precision, with
only 17 of 750 screened patients (2.3%) wrongly flagged for follow-up. This is the cleanest
single number for the GP-facing tool: a reliable first-line filter before per-disease triage.

The per-class table allows the insurer to set different operating policies. For example, the
threshold for a rare but clinically important deficiency can be lowered to prioritise recall,
while a common or lower-risk class can use a stricter threshold to protect precision. The
rare-class precision (0.24 for NB, 0.21 for Scurvy) means roughly four in five rare-class
flags are healthy patients - acceptable in a screening workflow where every positive triggers
clinical follow-up rather than a direct diagnosis.

The main deployment caveat is that independent binary models can flag more than one class for
the same patient. For screening, that may be acceptable: multiple positive flags can be routed
to clinical review. If the product must output exactly one diagnosis, an additional tie-breaker
would be needed.

Ethics and equity - Indigenous Australians: The absence of Aboriginal and Torres Strait Islander
status in this dataset is a material deployment risk that must be surfaced in the business impact.
Experiment 3's feature importance showed that symptom flags and intake columns dominate the model.
These features have systematically different distributions in Indigenous communities: higher rates
of food insecurity (affecting intake features), higher disease prevalence of deficiency conditions,
and different health-seeking patterns (which would affect symptom reporting and completeness).
Before deploying any operating threshold from this experiment in a GP clinic that serves
predominantly Indigenous patients, the insurer should: (a) validate that per-class recall at the
chosen thresholds is acceptable on a representative Indigenous cohort; (b) acknowledge that the
model was not trained on any identified Indigenous patients; (c) note that the false-positive
burden (which falls disproportionately on the majority population in this dataset) may be
distributed very differently in an Indigenous health context. Deployment in any Aboriginal
Community Controlled Health Service (ACCHS) setting should require community-level consent and
model validation at the population level.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## H. Experiment Outcomes

# %%
# My experiment outcome for Experiment 4 is:
experiment_outcome = """
Hypothesis Confirmed.

The one-vs-rest framing produced useful per-class precision-recall views and clear operating
thresholds. RandomForest was the best model for every class by validation average precision,
confirming the experiment-2 choice of RF-B as the strongest model family.

Using recall-oriented F2 thresholds, the approach produced high test recall for every class:
Anemia 0.948, Healthy 0.938, Night_Blindness 0.811, Rickets_Osteomalacia 0.924, and Scurvy
0.958. The 80% recall target stated in Objective 1 is therefore met on every class.

At the screening-gate level (deficient vs healthy), the inverted Healthy classifier catches
95.4% of deficient patients at 96.4% precision on test, with only 17 of 750 screened patients
flagged unnecessarily.

Known limitation: rare-class precision is low (NB 0.242, Scurvy 0.211). Roughly four in five
rare-class flags are healthy patients, so the method is useful for triage but not as a
standalone final diagnosis for the rare disease classes. NB test average precision (0.729) is
notably higher than val (0.623), which on a support of 37 positives is likely small-sample
noise; cross-validated threshold selection is recommended before deployment.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
# My experiment results explanation for Experiment 4 is:
experiment_results_explanations = """
Key results after running the notebook:

  - RandomForest had the highest validation average precision for all five classes.
  - RandomForest test average precision was strong for Anemia (0.960), Healthy (0.982), and
    Rickets_Osteomalacia (0.971).
  - Night_Blindness remained harder, but the high-recall binary RF threshold caught most true
    cases: threshold 0.069, test precision 0.242, test recall 0.811. The test confusion matrix
    shows 30 true positives, 7 false negatives, and 94 false positives.
  - Scurvy achieved the highest recall under the screening threshold: threshold 0.036, test
    precision 0.211, test recall 0.958. The test confusion matrix shows 23 true positives,
    1 false negative, and 86 false positives.
  - Deficient-vs-Healthy screening gate (Healthy classifier inverted): test recall 0.954,
    test precision 0.964. Only 17 of 750 screened patients are healthy patients incorrectly
    flagged for follow-up, and only 22 of 477 deficient patients are missed. This is the
    clearest single number for the GP-facing screening tool.

New insight: one-vs-rest binary screening is more interpretable than a single multiclass macro
score. It shows exactly which diseases have reliable ranking quality and where the precision/
recall trade-off is clinically expensive. It also confirms that the rare classes can be made
high-recall, but only by accepting a large false-positive review workload.

Recommended next steps:

  1. Keep RandomForest as the primary model family. HistGradientBoosting did not beat RF on any
     class by validation average precision in this run.
  2. Re-select thresholds using cross-validated out-of-fold probabilities on the training data
     instead of a single validation split. This is especially important for Scurvy, where there
     are only 24 validation positives and 24 test positives.
  3. Consider CalibratedClassifierCV for the final RF models if the probability values will be
     presented as risk scores. Calibration is less important if probabilities are only used for
     ranking and thresholding.
  4. For deployment, treat independent positive flags as screening alerts rather than final
     diagnoses. If multiple classes are positive for the same patient, send the case to clinical
     review or add a tie-break rule.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# ---
# ## References
#
# - Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5-32.
# - Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine.
#   *Annals of Statistics, 29*(5), 1189-1232.
# - Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why tree-based models still outperform
#   deep learning on tabular data. *Advances in Neural Information Processing Systems, 35*.
# - Davis, J., & Goadrich, M. (2006). The relationship between precision-recall and ROC curves.
#   *Proceedings of ICML 2006*.
# - Australian Institute of Health and Welfare (AIHW). (2022). *The health of Aboriginal and
#   Torres Strait Islander peoples*. AIHW.
# - Zou, Q., Xie, S., Lin, Z., Wu, M., & Ju, Y. (2016). Finding the best classification threshold
#   in imbalanced classification. *Big Data Research, 5*, 2-8.

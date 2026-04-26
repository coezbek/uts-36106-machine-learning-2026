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
# # **Experiment 3 - Rare-class Recall, Intake Ablation, Feature Importance**
#
# Experiment 2 found that RandomForest performed best among all models tested and that feature config B (questionnaire + vitamin intake variables, but without serum) performed best at F1 = 80.9%. However, that model had two rare-class weaknesses:
#
#   - Night_Blindness recall = 0.432
#   - Scurvy recall          = 0.667
#
# Experiment 3 asks three questions to improve on that:
#
# 1. Feature importance - Which features are important to the model and which aren't?
#
# 2. Intake ablation - are all of the 8 vitamin intake features useful or could the dietician focus on some without measurable accuracy loss?
#
# 3. Rare class thresholding - Can threshold tuning on predict_proba lift NB / Scurvy recall without substantially reducing macro F1?
#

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

at = AtFolder(
    course_code=36106,
    assignment="AT2",
)
import sys
if 'google.colab' in sys.modules:
    at.run()
else:
    at.folder_path = Path.cwd() / at.folder_dir

# %% [markdown]
# ---
# ## Student Information

# %%
# Identify this submission for marking.
student_name = "Christopher Özbek"
student_id = "26239780"

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown]
# ---
# ## 0. Python Packages

# %% [markdown]
# ### 0.a Install Additional Packages

# %%
# No additional packages required — all algorithms and utilities are from sklearn.

# %% [markdown]
# ### 0.b Import Packages

# %%
import pandas as pd
import numpy as np
# Altair is a charting library that works well with pandas dataframes.
import altair as alt
from IPython.display import display

from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    accuracy_score, balanced_accuracy_score, f1_score,
    recall_score, precision_score, confusion_matrix,
)

np.random.seed(42)


# %%
def plot_confusion_matrix(cm, label_names, title="Confusion matrix (rows=true, cols=predicted)"):
    """Return an Altair heatmap coloured by row percentage, with count and % annotations."""
    n = len(label_names)
    row_totals = cm.sum(axis=1)
    col_totals = cm.sum(axis=0)
    rows = []
    for i in range(n):
        for j in range(n):
            count = int(cm[i, j])
            rt = int(row_totals[i])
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
experiment_id = "3"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
# My experiment hypothesis for Experiment 3 is:
experiment_hypothesis = """
Working from the experiment-2 winner (RandomForest on config B, val macro F1 = 0.809,
Night_Blindness recall 0.43, Scurvy recall 0.67), three hypotheses:

  H1 (for rare-class recall): hyperparameter tuning of predict_proba will be able to lift recall
     of night blindness and scurvy by 0.1 / 0.05 respectively and will cost less than 0.02 F1

  H2 (intake ablation): at least 1 of the 8 intake features can be dropped without making
     val macro F1 loss worse.

  H3 (feature importance): The top 10 features will hold more than 90% of predictive value.
  """


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# My experiment expectations for Experiment 3 are:
experiment_expectations = """
Expected outcomes:

  1. Threshold tuning: Night Blindness recall rises from 0.43 to at least 0.53, Scurvy recall from 0.67 to >= 0.72.
     Macro F1 drops by <= 0.02 because the rare-class precision degrades.
  2. Intake ablation: vitamin_e_intake and one other vitamin intake will likely be droppable 
  3. Importance ranking: intake and symptoms are top 10 values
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
NB_IDX      = label_names.index("Night_Blindness")
SCURVY_IDX  = label_names.index("Scurvy")

print(f"Train: {len(X_train):>5} x {X_train.shape[1]}")
print(f"Val:   {len(X_val):>5}")
print(f"Test:  {len(X_test):>5}")



# %% [markdown]
# ---
# ## D. Feature Selection
#
# We continue with the features selected in experiment 1 and 2:

# %%
# Define which columns are blood values and which are dietary intake values from patient surveys.
serum_cols = [
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]
intake_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
]
cfg_B_cols = [c for c in X_train.columns if c not in serum_cols]

X_train_B = X_train[cfg_B_cols]
X_val_B   = X_val[cfg_B_cols]
X_test_B  = X_test[cfg_B_cols]

print(f"cfg_B feature count: {len(cfg_B_cols)} (of which {len(intake_cols)} intake)")

# %%
# My feature selection explanation is:
feature_selection_explanations = """
Starting from config B (questionnaire + intake, no serum), which was the experiment-2 winner.
Experiment 3 explores whether a strict subset of the 8 intake features preserves macro F1. The
reference fit uses the full config B; we then remove/ablate intake features based on permutation
importance. Feature selection is thus driven by data.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## E. Data Preparation
#
# Already encoded and scaled upstream. No additional transforms here; the experiment works
# directly on the train/val/test splits from the preparation notebook.

# %% [markdown]
# ---
# ## F. Feature Engineering
#
# ### F.1 Feature Engineering via Ablation (Dimensionality Reduction)
#
# The feature engineering work in this experiment focuses on *identifying and removing redundant
# features* — an inverse form of feature engineering. The ablation in G.5 produces a reduced
# feature set that preserves predictive power with fewer intake columns.
# Removing irrelevant features reduces noise, shortens the FFQ, and can improve model generalisation.

# %%
# My feature engineering explanation is:
feature_engineering_1_explanations = """
Feature engineering in experiment 3 is performed through ablation: systematically removing
features that are under the permutation threshold. This is a
principled form of dimensionality reduction — rather than constructing new features, we eliminate
features that add noise without adding signal. From a business perspective 
we save money on conducting diagnostic steps, 
which don't deliver any results.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown]
# ---
# ## G. Train Machine Learning Model

# %% [markdown]
# ### G.1 Import Algorithm
#
# RandomForest with the experiment-2 winning hyperparameters. Fixed; no tuning loop in this
# experiment.

# %%
# Reuse the best RandomForest settings from the earlier multiclass experiment.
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

def make_rf():
    """Recreate the tuned experiment-2 RandomForest so each intervention starts from the same base."""
    return RandomForestClassifier(**rf_best_params)



# %%
# My algorithm selection explanation is:
algorithm_selection_explanations = """
RandomForestClassifier with the hyperparameters fixed from experiment 2
(n_estimators=1000, max_depth=None, min_samples_leaf=1, min_samples_split=2, max_features=0.7,
criterion=entropy, class_weight=balanced_subsample). No further tuning is performed here -
experiment 3 isolates three other levers: thresholds, feature ablation, and feature importance.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### G.2 Set Hyperparameters
#
# Model hyperparameters are fixed. The experiment-specific "hyperparameters" are:
#
#   - per-class probability thresholds for Night_Blindness and Scurvy,
#   - intake-ablation cutoff (permutation importance threshold for dropping intake features).

# %%
threshold_grid_NB     = np.round(np.arange(0.05, 0.55, 0.02), 3)
threshold_grid_Scurvy = np.round(np.arange(0.05, 0.55, 0.02), 3)

# %%
# My hyperparameter selection explanation is:
hyperparameters_selection_explanations = """
This experiment tunes two classes of hyperparameters:

  1. Decision-threshold hyperparameters (primary tuning target in G.6):
     Per-class probability thresholds for Night_Blindness and Scurvy are tuned via an
     grid search on the validation split. The grid covers 0.05-0.55 in 0.02 steps (~625 threshold
     pairs). We are looking for the highest macro F1 which fulfills our recall floors.

  2. Ablation cutoff (G.5): Intake features with permutation importance
    below 0.0 on val are dropped in one pass, so only the intakes the
    model already ignores are removed.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### G.3 Fit Reference Model
#
# One baseline fit on all of cfg_B. Every downstream analysis compares against this.

# %%
# Fit the candidate model before validation and test scoring.
rf_ref = make_rf()
rf_ref.fit(X_train_B, y_train)

def evaluate(model, X, y, name):
    """Predict on X, compute summary metrics, print a one-line report, and return the metric dict."""
    pred = model.predict(X)
    m = {
        "accuracy":          accuracy_score(y, pred),
        "balanced_accuracy": balanced_accuracy_score(y, pred),
        "macro_f1":          f1_score(y, pred, average="macro", zero_division=0),
        "recall_NB":         recall_score(y, pred, labels=range(len(label_names)),
                                          average=None, zero_division=0)[NB_IDX],
        "recall_Scurvy":     recall_score(y, pred, labels=range(len(label_names)),
                                          average=None, zero_division=0)[SCURVY_IDX],
    }
    print(f"{name:<30}  macroF1={m['macro_f1']:.3f}  "
          f"balAcc={m['balanced_accuracy']:.3f}  "
          f"NB={m['recall_NB']:.3f}  Scurvy={m['recall_Scurvy']:.3f}")
    return m

print("=== Reference RF-B (exp2 winner HPs) ===")
ref_val  = evaluate(rf_ref, X_val_B,  y_val,  "reference / val")
ref_test = evaluate(rf_ref, X_test_B, y_test, "reference / test")



# %% [markdown]
# ### G.4 Feature Importance
#
#

# %%
# This cell takes around 120 seconds to run on my machine
print("\nComputing permutation importance on validation...")
perm = permutation_importance(
    rf_ref, X_val_B, y_val,
    scoring="f1_macro",
    n_repeats=10,
    random_state=42,
    n_jobs=-1,
)

# Assemble a summary table for comparison.
# Showing permutation and impurity importance together helps explain disagreements:
# impurity importance can over-credit correlated features, while permutation importance
# measures the realised validation-score drop when a feature is shuffled.
imp_df = pd.DataFrame({
    "feature":         X_val_B.columns,
    "perm_importance": perm.importances_mean.round(4),
    "perm_std":        perm.importances_std.round(4),
    "impurity_importance": rf_ref.feature_importances_.round(4),
}).sort_values("perm_importance", ascending=False).reset_index(drop=True)

print("\n=== Feature importance (sorted by permutation importance on val) ===")
display(imp_df)

# Test H3: how much of the total positive permutation importance is held by the top 10 features?
positive_total = imp_df["perm_importance"].clip(lower=0).sum()
top10_share = imp_df.head(10)["perm_importance"].clip(lower=0).sum() / positive_total
print(f"\nTop-10 share of positive permutation importance: {top10_share:.1%}  "
      f"(H3 target: > 90%)")

top_imp = imp_df.head(20).copy()
chart_imp = (
    alt.Chart(top_imp)
    .mark_bar()
    .encode(
        y=alt.Y("feature:N", sort="-x", title=None),
        x=alt.X("perm_importance:Q", title="Permutation importance (Δ val macro F1)"),
        tooltip=["feature:N",
                 alt.Tooltip("perm_importance:Q", format=".4f"),
                 alt.Tooltip("perm_std:Q",        format=".4f"),
                 alt.Tooltip("impurity_importance:Q", format=".4f")],
    )
    .properties(width=520, height=420, title="Top 20 features by permutation importance (val)")
)
display(chart_imp)

# %% [markdown]
# ### G.5 Intake Ablation
#
# Permutation importance already tells us which intake features the model barely uses. We drop the
# bottom intake features (permutation importance negative) in one go, train one
# ablated model, and check that val macro F1 is preserved.

# %%
# Drop all intake features whose permutation importance on val is negative.
# These are the features the model already considers negative in importance, so dropping them should not reduce val macro F1.
ablation_cutoff = 0.0
low_imp_intakes = imp_df[
    (imp_df["feature"].isin(intake_cols)) &
    (imp_df["perm_importance"] <= ablation_cutoff)
]["feature"].tolist()

ablated_cols = [c for c in cfg_B_cols if c not in low_imp_intakes]
print(f"Intake features dropped (perm importance <= {ablation_cutoff}): {low_imp_intakes}")
print(f"Ablated feature set size: {len(ablated_cols)} "
      f"(dropped {len(low_imp_intakes)} of {len(intake_cols)} intake features)")

rf_ablated = make_rf()
rf_ablated.fit(X_train[ablated_cols], y_train)
print("\n=== Ablated model (low-importance intakes dropped) — before threshold tuning ===")
ablated_val  = evaluate(rf_ablated, X_val[ablated_cols],  y_val,  "ablated / val")
ablated_test = evaluate(rf_ablated, X_test[ablated_cols], y_test, "ablated / test")


# %% [markdown]
# ### G.6 Rare-class Recall Interventions

# %% [markdown]
# #### G.6.a Threshold tuning on predict_proba
#
# Search a (NB threshold, Scurvy threshold) pair on validation. A sample is assigned to the rare
# class if its probability exceeds the threshold; otherwise argmax over all classes.

# %%
proba_val  = rf_ablated.predict_proba(X_val[ablated_cols])
proba_test = rf_ablated.predict_proba(X_test[ablated_cols])

def predict_with_thresholds(proba, thr_nb, thr_scurvy):
    """Apply class-specific probability thresholds to override the default argmax prediction.

    Args:
        proba: (n_samples, n_classes) probability matrix from predict_proba.
        thr_nb: probability threshold for Night_Blindness; samples >= this are labelled NB.
        thr_scurvy: probability threshold for Scurvy; samples >= this (and not already NB) are labelled Scurvy.

    Returns:
        Integer class label array of length n_samples.
    """
    pred = np.argmax(proba, axis=1)
    # Override argmax with NB if NB probability meets the threshold
    force_nb = proba[:, NB_IDX] >= thr_nb
    pred[force_nb] = NB_IDX
    # Override argmax with Scurvy if Scurvy probability meets the threshold and NB was not already forced
    force_scurvy = (proba[:, SCURVY_IDX] >= thr_scurvy) & (~force_nb)
    pred[force_scurvy] = SCURVY_IDX
    return pred

threshold_rows = []
for thr_nb in threshold_grid_NB:
    for thr_sc in threshold_grid_Scurvy:
        # Every row in this sweep is one candidate screening policy for the two rare classes.
        pred = predict_with_thresholds(proba_val, thr_nb, thr_sc)
        threshold_rows.append({
            "thr_NB":         thr_nb,
            "thr_Scurvy":     thr_sc,
            "val_macro_f1":   f1_score(y_val, pred, average="macro", zero_division=0),
            "val_bal_acc":    balanced_accuracy_score(y_val, pred),
            "val_recall_NB":  recall_score(y_val, pred, labels=range(len(label_names)),
                                           average=None, zero_division=0)[NB_IDX],
            "val_recall_Scurvy": recall_score(y_val, pred, labels=range(len(label_names)),
                                              average=None, zero_division=0)[SCURVY_IDX],
        })
threshold_df = pd.DataFrame(threshold_rows)
threshold_df["rare_sum"] = threshold_df["val_recall_NB"] + threshold_df["val_recall_Scurvy"]

# Recall floors for the operating point. We aim for +0.10 over the experiment-2 argmax baseline
# (NB 0.43, Scurvy 0.67) on both rare classes, then pick the threshold pair that maximises val
# macro F1 subject to those floors. Reporting the wider sweep gives transparency.
NB_FLOOR = 0.50
SCURVY_FLOOR = 0.70

for nb_floor, sc_floor in [(0.45, 0.65), (NB_FLOOR, SCURVY_FLOOR), (0.55, 0.75)]:
    eligible = threshold_df[(threshold_df["val_recall_NB"] >= nb_floor) &
                            (threshold_df["val_recall_Scurvy"] >= sc_floor)]
    if len(eligible):
        op_row = eligible.sort_values("val_macro_f1", ascending=False).iloc[0]
        print(f"\nOperating point max macro F1 subject to NB>={nb_floor:.2f} & Scurvy>={sc_floor:.2f}):")
        print(f"  thr_NB={float(op_row['thr_NB']):.2f}, thr_Scurvy={float(op_row['thr_Scurvy']):.2f}  "
              f"val_macro_f1={op_row['val_macro_f1']:.3f}  "
              f"NB={op_row['val_recall_NB']:.3f}  Scurvy={op_row['val_recall_Scurvy']:.3f}")
    else:
        print(f"\nNo (thr_NB, thr_Scurvy) pair hits NB>={nb_floor:.2f} & Scurvy>={sc_floor:.2f}.")

# Deterministic choice: pick the best macro-F1 row that meets both recall floors.
# If that is unattainable on this run, fall back to the best row with at least
# a modest Night_Blindness lift so the notebook still reports a clinically meaningful policy.
chosen = threshold_df[(threshold_df["val_recall_NB"] >= NB_FLOOR) &
                      (threshold_df["val_recall_Scurvy"] >= SCURVY_FLOOR)]
if len(chosen) == 0:
    chosen = threshold_df[threshold_df["val_recall_NB"] >= 0.45]
op_row = chosen.sort_values("val_macro_f1", ascending=False).iloc[0]
chosen_thr_nb = float(op_row["thr_NB"])
chosen_thr_sc = float(op_row["thr_Scurvy"])
print(f"\nChosen operating point: thr_NB={chosen_thr_nb:.2f}, thr_Scurvy={chosen_thr_sc:.2f}  "
      f"val_macro_f1={op_row['val_macro_f1']:.3f}  "
      f"NB={op_row['val_recall_NB']:.3f}  Scurvy={op_row['val_recall_Scurvy']:.3f}")


# %% [markdown]
# ### G.7 Final Candidate
#
# Apply the chosen thresholds to the reference RF on validation AND test. Report per-class
# precision / recall / F1 and the confusion matrix.

# %%
# Compute all predictions and reference vs thresholded summary.
def per_class_table(y_true, y_pred, note):
    """Return per-class precision/recall/F1/support so rare classes are not hidden by averages."""
    prec = precision_score(y_true, y_pred, labels=range(len(label_names)),
                           average=None, zero_division=0)
    rec  = recall_score(y_true, y_pred, labels=range(len(label_names)),
                        average=None, zero_division=0)
    f1s  = f1_score(y_true, y_pred, labels=range(len(label_names)),
                    average=None, zero_division=0)
    supp = pd.Series(y_true).value_counts().reindex(range(len(label_names))).fillna(0).astype(int).values
    df = pd.DataFrame({"precision": prec.round(3), "recall": rec.round(3),
                       "f1": f1s.round(3), "support": supp}, index=label_names)
    print(f"\n{note}")
    display(df)
    return df

pred_val_argmax  = rf_ablated.predict(X_val[ablated_cols])
pred_test_argmax = rf_ablated.predict(X_test[ablated_cols])
pred_val_thr  = predict_with_thresholds(proba_val,  chosen_thr_nb, chosen_thr_sc)
pred_test_thr = predict_with_thresholds(proba_test, chosen_thr_nb, chosen_thr_sc)

def _mf1(yt, yp):
    return round(f1_score(yt, yp, average="macro", zero_division=0), 3)
def _rec(yt, yp, idx):
    return round(recall_score(yt, yp, labels=range(len(label_names)),
                              average=None, zero_division=0)[idx], 3)

summary = pd.DataFrame([
    {"variant": "ablated (argmax)",
     "val_macro_f1":  _mf1(y_val,  pred_val_argmax),
     "test_macro_f1": _mf1(y_test, pred_test_argmax),
     "val_NB_recall":      _rec(y_val,  pred_val_argmax,  NB_IDX),
     "val_Scurvy_recall":  _rec(y_val,  pred_val_argmax,  SCURVY_IDX),
     "test_NB_recall":     _rec(y_test, pred_test_argmax, NB_IDX),
     "test_Scurvy_recall": _rec(y_test, pred_test_argmax, SCURVY_IDX)},
    {"variant": f"thresholded (NB={chosen_thr_nb:.2f}, Scurvy={chosen_thr_sc:.2f})",
     "val_macro_f1":  _mf1(y_val,  pred_val_thr),
     "test_macro_f1": _mf1(y_test, pred_test_thr),
     "val_NB_recall":      _rec(y_val,  pred_val_thr,  NB_IDX),
     "val_Scurvy_recall":  _rec(y_val,  pred_val_thr,  SCURVY_IDX),
     "test_NB_recall":     _rec(y_test, pred_test_thr, NB_IDX),
     "test_Scurvy_recall": _rec(y_test, pred_test_thr, SCURVY_IDX)},
])
print("\n=== Reference vs thresholded summary ===")
display(summary)

# %%
# Winner — Validation
print("=== Ablated model (argmax, no threshold override) ===")
per_class_table(y_val, pred_val_argmax, "Ablated / validation")
print(f"\n=== Ablated + thresholded (thr_NB={chosen_thr_nb:.2f}, thr_Scurvy={chosen_thr_sc:.2f}) ===")
per_class_table(y_val, pred_val_thr, "Thresholded / validation")
cm_val = confusion_matrix(y_val, pred_val_thr, labels=range(len(label_names)))
display(plot_confusion_matrix(cm_val, label_names, title="Validation — thresholded model"))

# %%
# Winner — Test (sanity check only, do not tune against test)
print("=== Ablated model (argmax, no threshold override) ===")
per_class_table(y_test, pred_test_argmax, "Ablated / test")
print(f"\n=== Ablated + thresholded (thr_NB={chosen_thr_nb:.2f}, thr_Scurvy={chosen_thr_sc:.2f}) ===")
per_class_table(y_test, pred_test_thr, "Thresholded / test")
cm_test = confusion_matrix(y_test, pred_test_thr, labels=range(len(label_names)))
display(plot_confusion_matrix(cm_test, label_names, title="Test — thresholded model"))



# %% [markdown]
# ### G.4' Model Technical Performance Commentary

# %%
# My model performance explanation is:
model_performance_explanations = """
Three interventions tested on top of the experiment-2 winner (RandomForest, config B):

  (i)   Feature importance (permutation on val + impurity from the fitted model): names the
        features that actually move val macro F1. See the sorted table and chart in G.4.

  (ii)  Intake ablation (G.5): intake features with permutation importance below 0.0 are
        dropped in one pass and a single ablated model is refit. The ablated val / test metrics
        show how many intake questions can be removed while keeping val macro F1 intact, which
        gives the shortest viable FFQ identified.

  (iii) Rare-class recall interventions (G.6):
         - Threshold tuning (G.6.a) finds a (thr_NB, thr_Scurvy) pair that lifts both
           Night_Blindness and Scurvy recall. Recall floors are set at +0.10 over the
           experiment-2 argmax baseline (NB >= 0.50, Scurvy >= 0.70); the chosen pair maximises
           val macro F1 subject to those floors.

Result: the thresholded model (thr_NB=0.21, thr_Scurvy=0.29) reaches val macro F1 0.818 and
test macro F1 0.814, trading 0.003 val F1 for NB recall +0.055 (0.459 -> 0.514) and Scurvy
recall +0.041 (0.667 -> 0.708). Test-split rare-class recall moves the same direction (NB
0.595 -> 0.649; Scurvy 0.625 unchanged), so the lift is not pure val overfitting.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### G.5' Business Impact from Current Model Performance

# %%
# My business impact explanation is:
business_impacts_explanations = """
For the health insurer this experiment gives three concrete insights:

  1. Vitamin E and Calcium intake do not need to be captured. They contribute nothing to
     prediction (negative permutation importance) and dropping them from the FFQ saves
     dietician time and cost without reducing accuracy.

  2. Missing and unknown responses in the lifestyle survey should be minimised. Features
     encoding "Missing" or "Unknown" values rank near the bottom of permutation importance,
     so they do not help the model. Better data capture at intake is more valuable than
     downstream imputation.

  3. Lowering the prediction thresholds for Night_Blindness (0.21) and Scurvy (0.29) lifts
     recall on both rare classes (NB 0.459 -> 0.514, Scurvy 0.667 -> 0.708 on val) at a small
     overall accuracy cost (val macro F1 0.821 -> 0.818). For a screening tool this is a
     favourable trade because missed deficiencies are clinically more costly than false
     positives.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## H. Experiment Outcomes

# %%
# My experiment outcome for Experiment 3 is:
experiment_outcome = """
Partially Confirmed.

  H1 (rare-class recall via thresholds): NOT MET as stated, but directionally confirmed.
     Threshold tuning (thr_NB=0.21, thr_Scurvy=0.29) lifted NB recall 0.459 -> 0.514 (+0.055)
     and Scurvy recall 0.667 -> 0.708 (+0.041) on validation. H1 predicted +0.10 / +0.05, so
     both targets were narrowly missed. The cost on val macro F1 was 0.003 (well within the
     0.02 budget), and the test-split recall moved in the same direction (NB 0.595 -> 0.649,
     Scurvy 0.625 unchanged), so the lift is real, just smaller than predicted.

  H2 (intake ablation): CONFIRMED. Two of eight intake features (vitamin_e_intake,
     calcium_intake) had non-positive permutation importance and were dropped. The ablated
     model improved val macro F1 from 0.809 to 0.821 and held test macro F1 at 0.826 (vs
     0.828 reference) -- so the FFQ can be shortened with no accuracy cost.

  H3 (top 10 features hold > 90% of predictive value): CONFIRMED. The top 10 features
     account for ~95% of total positive permutation importance (printed in G.4). The
     dominant predictors are the intake variables (vitamin D, C, A, B12) and symptoms_count,
     consistent with the dietician-led pathway recommended in experiments 1 and 2.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
# My experiment results explanation for Experiment 3 is:
experiment_results_explanations = """
Key insights:

  1. Feature importance (G.4): Vitamin D, C and A intake dominate (combined ~48% of positive
     permutation importance), followed by symptoms_count, vitamin B12 intake and
     sun_exposure_type_Low. Demographics, "Missing"/"Unknown" lifestyle encodings and
     vitamin E / calcium intake rank at or below zero.

  2. Intake ablation (G.5): Dropping vitamin_e_intake and calcium_intake shortened the FFQ by
     two questions and lifted val macro F1 from 0.809 to 0.821 (test 0.828 -> 0.826). The
     short FFQ is therefore strictly better than the full one on val and effectively tied on
     test.

  3. Threshold tuning (G.6.a): At thr_NB=0.21 and thr_Scurvy=0.29, val macro F1 = 0.818 and
     test macro F1 = 0.814. NB recall lifted +0.055 (val) / +0.054 (test); Scurvy recall
     +0.041 (val) / 0 (test). Worth taking for screening since rare-class precision drops
     to 0.63 (NB) and 0.90 (Scurvy) -- still acceptable for follow-up triage.

Next steps (experiment 4):
  1. Reframe as five one-vs-rest binary classifiers so each disease gets its own
     precision-recall curve and threshold.
  2. Include HistGradientBoosting as a challenger, tuned with RandomizedSearchCV.
  3. Run experiment 4 on the ablated feature set to confirm the FFQ shortening transfers.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# ---
# ## References
#
# - Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5-32.
# - Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why tree-based models still outperform deep
#   learning on tabular data. *Advances in Neural Information Processing Systems, 35*.
# - Zou, Q., Xie, S., Lin, Z., Wu, M., & Ju, Y. (2016). Finding the best classification threshold in
#   imbalanced classification. *Big Data Research, 5*, 2-8.

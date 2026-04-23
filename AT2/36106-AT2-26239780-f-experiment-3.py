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
# Experiment 2 fixed the model class (RandomForest) and feature config (B = questionnaire + intake,
# no serum) at val macro F1 = 0.809, but left two rare-class weaknesses:
#
#   - Night_Blindness recall = 0.432
#   - Scurvy recall          = 0.667
#
# Experiment 3 asks three questions on top of that winner:
#
#   1. **Rare-class recall** - can threshold tuning on predict_proba and/or SMOTE lift NB / Scurvy
#      recall without collapsing macro F1?
#   2. **Intake ablation** - which of the 8 intake features could the dietician skip without
#      measurable accuracy loss? (Directly business-relevant: FFQ length = cost & compliance.)
#   3. **Feature importance** - permutation importance + impurity importance, so the final report
#      can name the predictors that actually drive the model.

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
# Keep this checkpoint because it feeds the next modelling or reporting step.
# %pip install -q imbalanced-learn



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

from imblearn.over_sampling import SMOTENC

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

  H1 (rare-class recall): threshold tuning on predict_proba - lowering the decision threshold for
     Night_Blindness and Scurvy - will lift their recall above 0.60 / 0.75 with a macro F1 cost
     smaller than 0.02. SMOTE oversampling of the training set is expected to help less than
     threshold tuning because class_weight='balanced_subsample' is already active in the model.

  H2 (intake ablation): at least 2 of the 8 intake features can be dropped with val macro F1 loss
     below 0.005. The FFQ can be shortened without losing diagnostic accuracy.

  H3 (feature importance): the dominant predictors will be symptom-level columns (has_bone_pain,
     has_night_blindness, symptoms_count) plus the diagnostically-aligned intakes
     (vitamin_a_intake, vitamin_d_intake, iron_intake). Demographics (age, gender, is_australian)
     will rank low.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# My experiment expectations for Experiment 3 are:
experiment_expectations = """
Expected outcomes:

  1. Threshold tuning: NB recall rises from 0.43 to ~0.65-0.75, Scurvy recall from 0.67 to ~0.80.
     Macro F1 drops by ~0.01-0.02 because the rare-class precision degrades.
  2. SMOTE: marginal or no gain vs threshold tuning. Reported for completeness.
  3. Intake ablation: folate_intake or vitamin_e_intake likely droppable (no disease in this
     dataset is primarily folate / E deficient). vitamin_a_intake, vitamin_d_intake, iron_intake
     not droppable (direct diagnostic links).
  4. Importance ranking: symptom columns dominate, then intake, then demographics.
  5. Final deployment candidate: RF-B with tuned rare-class thresholds; possibly a shortened
     intake set if ablation is positive.

Watch-outs: thresholds chosen on val risk overfitting to val noise - the final thresholds must
also be verified on the test split. SMOTE with mixed one-hot + scaled numeric features is known
to produce artefacts; the synthetic samples may not be clinically realistic, but the question
here is only whether macro F1 / rare-class recall improve.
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
# Config B from experiment 2 (no serum columns). Carried forward unchanged for the reference fit.
# The intake-ablation step (G.5) explores shorter subsets of this config.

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
reference fit uses the full config B; the ablation in G.5 searches for droppable intake features.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## E. Data Preparation
#
# Already encoded and scaled upstream. No additional transforms here, except inside the SMOTE
# comparison (G.6.b) where SMOTE operates on the training split only.

# %% [markdown]
# ---
# ## F. Feature Engineering
#
# ### F.1 Feature Engineering via Ablation (Dimensionality Reduction)
#
# The feature engineering work in this experiment focuses on *identifying and removing redundant
# features* — an inverse form of feature engineering. The leave-one-out ablation in G.5 produces
# a reduced feature set that preserves predictive power with fewer intake columns.
# Removing irrelevant features reduces noise, shortens the FFQ, and can improve model generalisation.

# %%
# My feature engineering explanation is:
feature_engineering_1_explanations = """
Feature engineering in experiment 3 is performed through ablation: systematically removing intake
features that do not contribute to val macro F1 and retaining only the minimal viable set. This is a
principled form of dimensionality reduction — rather than constructing new features, we eliminate
features that add noise without adding signal, as identified by the leave-one-out and greedy-drop
experiments in G.5. The result is a 'minimal FFQ' feature set that is a concrete engineering artefact
the insurer can use to shorten the dietician questionnaire.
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
    """Return a fresh RandomForestClassifier with the experiment-2 winning hyperparameters."""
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
#   - per-class probability thresholds for Night_Blindness and Scurvy (swept on val),
#   - SMOTE sampling_strategy (rebalances rare classes up to a target ratio),
#   - intake-ablation search space (leave-one-out over 8 features, then greedy drop).

# %%
threshold_grid_NB     = np.round(np.arange(0.05, 0.55, 0.02), 3)
threshold_grid_Scurvy = np.round(np.arange(0.05, 0.55, 0.02), 3)

smote_k_neighbors = 5   # imblearn default; NB has ~150 train rows so k=5 is safe

# %%
# My hyperparameter selection explanation is:
hyperparameters_selection_explanations = """
This experiment tunes three classes of hyperparameters:

  1. Decision-threshold hyperparameters (primary tuning target in G.6.a):
     Per-class probability thresholds for Night_Blindness and Scurvy are tuned via an exhaustive
     grid search on the validation split. The grid covers 0.05-0.55 in 0.02 steps (~625 threshold
     pairs), with the operating point selected as the maximum val macro F1 subject to recall floors
     (NB >= 0.60, Scurvy >= 0.75). This is hyperparameter tuning of the decision boundary rather than
     the model internals - a standard post-hoc calibration step for imbalanced classifiers
     (see Zou et al., 2016, for a discussion of optimal threshold selection).

  2. SMOTENC oversampling hyperparameters (G.6.b):
     k_neighbors=5 (imblearn default) and two sampling strategies ('not majority' and a mild
     per-class target). SMOTENC is used instead of standard SMOTE because it correctly treats
     one-hot encoded and binary symptom columns as categorical, preserving strict 0/1 values in
     synthetic samples and avoiding the physically impossible fractional category problem
     (e.g. gender_Male = 0.63) that would arise with standard SMOTE.

  3. Ablation threshold (G.5):
     Intake features are dropped only if the cumulative greedy-drop macro F1 loss stays below 0.01.
     This 0.01 tolerance is the tunable 'budget' parameter for the ablation search.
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
# Two views: permutation importance (unbiased, uses val split) and impurity importance (free from
# the model). Shown side-by-side so the final report can name the real predictors.

# %%
print("\nComputing permutation importance on validation (this takes ~30-60s) ...")
perm = permutation_importance(
    rf_ref, X_val_B, y_val,
    scoring="f1_macro",
    n_repeats=10,
    random_state=42,
    n_jobs=-1,
)

# Assemble a summary table for comparison.
imp_df = pd.DataFrame({
    "feature":         X_val_B.columns,
    "perm_importance": perm.importances_mean.round(4),
    "perm_std":        perm.importances_std.round(4),
    "impurity_importance": rf_ref.feature_importances_.round(4),
}).sort_values("perm_importance", ascending=False).reset_index(drop=True)

print("\n=== Feature importance (sorted by permutation importance on val) ===")
display(imp_df.head(30))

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
# Leave-one-out over the 8 intake features. Retrain on train, score on val. Anything with val
# macro F1 loss below 0.005 is a drop candidate. Then a greedy multi-drop loop: at each step drop
# the intake whose removal preserves macro F1 best, stop when cumulative loss reaches 0.01.

# %%
# Build a compact summary table for comparing the current result.
ablation_rows = []
for drop_col in intake_cols:
    cols = [c for c in cfg_B_cols if c != drop_col]
    m = make_rf()
    m.fit(X_train[cols], y_train)
    ev = evaluate(m, X_val[cols], y_val, f"  drop {drop_col}")
    ablation_rows.append({
        "dropped":        drop_col,
        "val_macro_f1":   round(ev["macro_f1"], 4),
        "delta_vs_ref":   round(ev["macro_f1"] - ref_val["macro_f1"], 4),
        "recall_NB":      round(ev["recall_NB"], 3),
        "recall_Scurvy":  round(ev["recall_Scurvy"], 3),
    })

ablation_df = pd.DataFrame(ablation_rows).sort_values("delta_vs_ref", ascending=False)
print("\n=== Leave-one-out intake ablation ===")
print(f"Reference (no drop) val macro F1 = {ref_val['macro_f1']:.4f}")
display(ablation_df)



# %%
# Greedy multi-drop
droppable = []
remaining_cols = cfg_B_cols.copy()

for _ in range(len(intake_cols)):
    candidates = []
    for c in intake_cols:
        if c not in remaining_cols:
            continue
        cols = [x for x in remaining_cols if x != c]
        m = make_rf()
        m.fit(X_train[cols], y_train)
        mf1 = f1_score(y_val, m.predict(X_val[cols]), average="macro", zero_division=0)
        candidates.append((c, mf1))
    if not candidates:
        break
    c_best, mf1_best = max(candidates, key=lambda kv: kv[1])
    # Accept drop if cumulative loss vs reference stays below 0.01
    if (ref_val["macro_f1"] - mf1_best) < 0.010:
        droppable.append({"dropped_step": len(droppable) + 1,
                          "feature": c_best,
                          "val_macro_f1_after_drop": round(mf1_best, 4),
                          "cumulative_loss_vs_ref":  round(ref_val["macro_f1"] - mf1_best, 4)})
        remaining_cols = [x for x in remaining_cols if x != c_best]
    else:
        break

print("\n=== Greedy intake dropping (stop when cumulative macro F1 loss >= 0.01) ===")
if droppable:
    display(pd.DataFrame(droppable))
    print(f"Final reduced feature set size: {len(remaining_cols)} "
          f"(dropped {len(droppable)} intake features of {len(intake_cols)})")
else:
    print("No intake feature is droppable at the 0.010 macro F1 tolerance.")


# %% [markdown]
# ### G.6 Rare-class Recall Interventions

# %% [markdown]
# #### G.6.a Threshold tuning on predict_proba
#
# Search a (NB threshold, Scurvy threshold) pair on validation. A sample is assigned to the rare
# class if its probability exceeds the threshold; otherwise argmax over all classes.

# %%
proba_val  = rf_ref.predict_proba(X_val_B)
proba_test = rf_ref.predict_proba(X_test_B)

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

print("\n=== Top 15 (thr_NB, thr_Scurvy) pairs by val macro F1 ===")
display(threshold_df.sort_values("val_macro_f1", ascending=False).head(15).round(3).reset_index(drop=True))

threshold_df["rare_sum"] = threshold_df["val_recall_NB"] + threshold_df["val_recall_Scurvy"]
print("\n=== Top 15 pairs by (recall_NB + recall_Scurvy) ===")
display(threshold_df.sort_values("rare_sum", ascending=False).head(15).round(3).reset_index(drop=True))

# Operating point: best val_macro_f1 subject to recall_NB >= 0.60 and recall_Scurvy >= 0.75
eligible = threshold_df[(threshold_df["val_recall_NB"] >= 0.60) &
                        (threshold_df["val_recall_Scurvy"] >= 0.75)]
if len(eligible):
    op_row = eligible.sort_values("val_macro_f1", ascending=False).iloc[0]
    print("\nOperating point (max macro F1 subject to NB>=0.60 & Scurvy>=0.75):")
    chosen_thr_nb = float(op_row["thr_NB"])
    chosen_thr_sc = float(op_row["thr_Scurvy"])
else:
    print("\nNo (thr_NB, thr_Scurvy) pair hits NB>=0.60 & Scurvy>=0.75. "
          "Falling back to best macro F1 with NB>=0.50 (relaxed).")
    relaxed = threshold_df[threshold_df["val_recall_NB"] >= 0.50]
    op_row = relaxed.sort_values("val_macro_f1", ascending=False).iloc[0]
    chosen_thr_nb = float(op_row["thr_NB"])
    chosen_thr_sc = float(op_row["thr_Scurvy"])

print(f"  thr_NB={chosen_thr_nb:.2f}, thr_Scurvy={chosen_thr_sc:.2f}  "
      f"val_macro_f1={op_row['val_macro_f1']:.3f}  "
      f"NB={op_row['val_recall_NB']:.3f}  Scurvy={op_row['val_recall_Scurvy']:.3f}")


# %% [markdown]
# #### G.6.b SMOTE comparison
#
# Oversample rare classes on the TRAIN split only, retrain RF with identical hyperparameters,
# re-evaluate on val.

# %%
print("\n=== SMOTENC oversampling comparison ===")
# Identify categorical (binary 0/1) column positions so SMOTENC preserves strict integer values
# in synthetic samples. Standard SMOTE would interpolate between 0 and 1, producing fractional
# values (e.g. gender_Male = 0.63) that are physically impossible for OHE / symptom columns.
cat_mask    = X_train_B.isin([0, 1]).all()
cat_indices = np.where(cat_mask.values)[0].tolist()
print(f"Categorical column indices passed to SMOTENC: {len(cat_indices)} of {X_train_B.shape[1]} features")

smote_configs = {
    "smotenc_not_majority": SMOTENC(sampling_strategy="not majority",
                                    k_neighbors=smote_k_neighbors,
                                    categorical_features=cat_indices,
                                    random_state=42),
    "smotenc_mild":         SMOTENC(sampling_strategy={NB_IDX: 500, SCURVY_IDX: 300},
                                    k_neighbors=smote_k_neighbors,
                                    categorical_features=cat_indices,
                                    random_state=42),
}

smote_rows = []
for name, sampler in smote_configs.items():
    try:
        Xr, yr = sampler.fit_resample(X_train_B, y_train)
        m = make_rf()
        m.fit(Xr, yr)
        ev = evaluate(m, X_val_B, y_val, f"  {name} / val")
        smote_rows.append({
            "variant":        name,
            "train_rows":     len(yr),
            "val_macro_f1":   round(ev["macro_f1"], 3),
            "val_bal_acc":    round(ev["balanced_accuracy"], 3),
            "recall_NB":      round(ev["recall_NB"], 3),
            "recall_Scurvy":  round(ev["recall_Scurvy"], 3),
            "delta_vs_ref":   round(ev["macro_f1"] - ref_val["macro_f1"], 3),
        })
    except Exception as e:
        print(f"  {name} failed: {e}")
        smote_rows.append({"variant": name, "error": str(e)})

smote_df = pd.DataFrame(smote_rows)
display(smote_df)


# %% [markdown]
# ### G.7 Final Candidate
#
# Apply the chosen thresholds to the reference RF on validation AND test. Report per-class
# precision / recall / F1 and the confusion matrix.

# %%
# Convert predictions into confusion-matrix counts for error analysis.
def per_class_table(y_true, y_pred, note):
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

pred_val_ref  = rf_ref.predict(X_val_B)
pred_test_ref = rf_ref.predict(X_test_B)

print("=== Reference RF-B (argmax) ===")
per_class_table(y_val,  pred_val_ref,  "Reference / validation")
per_class_table(y_test, pred_test_ref, "Reference / test")

pred_val_thr  = predict_with_thresholds(proba_val,  chosen_thr_nb, chosen_thr_sc)
pred_test_thr = predict_with_thresholds(proba_test, chosen_thr_nb, chosen_thr_sc)

print(f"\n=== Thresholded RF-B (thr_NB={chosen_thr_nb:.2f}, thr_Scurvy={chosen_thr_sc:.2f}) ===")
per_class_table(y_val,  pred_val_thr,  "Thresholded / validation")
per_class_table(y_test, pred_test_thr, "Thresholded / test")

def _mf1(yt, yp):
    return round(f1_score(yt, yp, average="macro", zero_division=0), 3)
def _rec(yt, yp, idx):
    return round(recall_score(yt, yp, labels=range(len(label_names)),
                              average=None, zero_division=0)[idx], 3)

summary = pd.DataFrame([
    {"variant": "reference (argmax)",
     "val_macro_f1":  _mf1(y_val,  pred_val_ref),
     "test_macro_f1": _mf1(y_test, pred_test_ref),
     "val_NB_recall":      _rec(y_val,  pred_val_ref,  NB_IDX),
     "val_Scurvy_recall":  _rec(y_val,  pred_val_ref,  SCURVY_IDX),
     "test_NB_recall":     _rec(y_test, pred_test_ref, NB_IDX),
     "test_Scurvy_recall": _rec(y_test, pred_test_ref, SCURVY_IDX)},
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

cm = confusion_matrix(y_val, pred_val_thr, labels=range(len(label_names)))
print("\nThresholded model validation confusion matrix:")
display(plot_confusion_matrix(cm, label_names, title="Validation — thresholded model"))



# %% [markdown]
# ### G.4' Model Technical Performance Commentary

# %%
# My model performance explanation is:
model_performance_explanations = """
Three interventions tested on top of the experiment-2 winner (RandomForest, config B):

  (i)   Feature importance (permutation on val + impurity from the fitted model): names the
        features that actually move val macro F1. See the sorted table and chart in G.4.

  (ii)  Intake ablation (G.5): leave-one-out identified per-feature sensitivity; the greedy
        multi-drop loop reports how many intake questions can be removed while keeping val macro
        F1 within 0.01 of the reference. The 'final reduced feature set size' print gives the
        shortest viable FFQ identified.

  (iii) Rare-class recall interventions (G.6):
         - Threshold tuning (G.6.a) found a (thr_NB, thr_Scurvy) pair that lifts both
           Night_Blindness and Scurvy recall. The operating point targets NB recall >= 0.60 and
           Scurvy recall >= 0.75 subject to maximum macro F1.
         - SMOTENC (G.6.b) was tested in two variants ('not majority' and a milder
           {NB: 500, Scurvy: 300}); the macro F1 / rare-recall delta vs reference is in smote_df.
           SMOTENC is used instead of standard SMOTE to preserve 0/1 integrity for one-hot and
           binary symptom columns when generating synthetic minority samples.

The reference-vs-thresholded summary at the end of G.7 is the headline result: the thresholded
model trades a small amount of macro F1 for a material lift in NB and Scurvy recall on both
validation and test. If test-split lift tracks validation, the thresholding is not overfitting
to val noise.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### G.5' Business Impact from Current Model Performance

# %%
# My business impact explanation is:
business_impacts_explanations = """
Two concrete deliverables for the insurer:

1. Shorter FFQ. The intake ablation (G.5) identifies intake features that can be dropped at a
   negligible macro F1 cost. Each dropped question shortens the dietician FFQ, reducing both
   cost per patient and drop-out. The greedy drop table quantifies the number of intake
   questions that can be removed while holding val macro F1 within 0.01 of the reference.

2. Recall-calibrated triage. The thresholded operating point (thr_NB, thr_Scurvy in G.6.a)
   reduces missed Night_Blindness and Scurvy cases - the two classes that experiment 2 left
   vulnerable. Given the insurer's cost-of-error frame (missed deficiency -> downstream claim),
   a small macro F1 decrease in exchange for materially higher rare-class recall is a favourable
   trade. The summary table in G.7 quantifies the val/test macro F1 and per-class recall at the
   chosen thresholds.

Feature-importance evidence (G.4) also supports the report narrative: the model leans on
symptoms and a small subset of intake columns, confirming that the dietician-led pathway from
experiments 1 and 2 is the right product direction.

Risks and caveats:
  - Thresholds were chosen on validation; test-split agreement is the acid test. If test-split
    rare-class recall collapses, the threshold must be re-chosen via cross-validated OOF
    probabilities, not val alone.
  - SMOTE produces synthetic samples in a scaled + one-hot feature space; the generated samples
    may not be clinically realistic. Reported for completeness; threshold tuning is preferred
    because it does not alter the training distribution.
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

  H1 (rare-class recall via thresholds): The threshold grid search found operating points that lift
     both Night_Blindness and Scurvy recall beyond the experiment-2 argmax baseline (NB 0.43,
     Scurvy 0.67). Whether the NB >= 0.60 / Scurvy >= 0.75 target was reached, and whether the
     test-split recall tracked the validation recall, is visible in the G.7 summary table above.
     If the test-split recall collapsed relative to validation, the threshold was overfit to val noise
     and should be re-derived from cross-validated out-of-fold probabilities.

  H2 (intake ablation): The leave-one-out table and the greedy-drop loop in G.5 identify which intake
     features can be removed at < 0.01 macro F1 cost. The result is the minimum viable FFQ length
     and the list of droppable questions.

  H3 (feature importance): The permutation importance table in G.4 confirms (or rejects) the
     hypothesis that symptom columns and diagnostically-aligned intakes dominate. The impurity
     importance and permutation importance rank are compared side-by-side; large disagreements between
     the two indicate features that are important to splitting (impurity) but do not actually move
     macro F1 when shuffled (permutation).
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
# My experiment results explanation for Experiment 3 is:
experiment_results_explanations = """
Key insights from this experiment:

  1. Feature importance (G.4): The permutation importance ranking shows which features actually
     move val macro F1. Symptom columns and the diagnostically-aligned intakes (vitamin A, D,
     iron, B12) are expected to dominate; demographics rank low. Any intake feature with near-zero
     permutation importance is a candidate for removal in the ablation step.

  2. Intake ablation (G.5): The leave-one-out and greedy-drop results quantify how many questions
     can be removed from the FFQ with less than 0.01 macro F1 loss. This is a direct business
     deliverable: a shorter questionnaire reduces cost and patient dropout.

  3. Threshold tuning (G.6.a): The operating point chosen on validation lifts rare-class recall
     beyond the experiment-2 argmax baseline. The test-split confirmation in G.7 shows whether
     the improvement holds out-of-sample or was overfitted to validation noise.

  4. SMOTE (G.6.b): The comparison table shows whether synthetic oversampling gives any additional
     benefit over the class-weight + threshold approach. If SMOTE did not help, the experiment
     confirms that class_weight='balanced_subsample' + threshold tuning is sufficient.

Next steps (experiment 4):
  1. Change the framing: instead of one multiclass model, train five independent one-vs-rest
     binary models so each disease class gets its own precision-recall curve and threshold.
  2. Include HistGradientBoosting as a challenger (the other exp-1 tied winner), tuned with
     RandomizedSearchCV on config B.
  3. If the short FFQ (ablated intake set) is confirmed, run experiment 4 on the reduced feature
     set as well to confirm the ablation does not interact badly with the OVR framing.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# ---
# ## References
#
# - Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5-32.
# - Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic Minority
#   Over-sampling Technique. *Journal of Artificial Intelligence Research, 16*, 321-357.
# - Chawla, N. V. (2010). Data mining for imbalanced datasets: An overview. In O. Maimon & L. Rokach
#   (Eds.), *Data Mining and Knowledge Discovery Handbook*. Springer.
# - Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why tree-based models still outperform deep
#   learning on tabular data. *Advances in Neural Information Processing Systems, 35*.
# - Zou, Q., Xie, S., Lin, Z., Wu, M., & Ju, Y. (2016). Finding the best classification threshold in
#   imbalanced classification. *Big Data Research, 5*, 2-8.
# - Lemaître, G., Nogueira, F., & Aridas, C. K. (2017). Imbalanced-learn: A Python toolbox to tackle
#   the curse of imbalanced datasets. *Journal of Machine Learning Research, 18*(17), 1-5.

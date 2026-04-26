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
# # **Experiment 1 - Model & Feature-Set Shootout**
#
# Find which sklearn model performs best, under which of the three realistic data-availability regimes
# defined in the EDA's business objective (questionnaire-only vs. +dietician FFQ vs. +pathology panel).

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
# No additional packages used

# %% [markdown]
# ### 0.b Import Packages

# %%
import pandas as pd
import numpy as np
# Altair is a charting library that works well with pandas dataframes.
import altair as alt
from IPython.display import display
import time

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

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
experiment_id = "1"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
# My experiment hypothesis for Experiment 1 is:
experiment_hypothesis = """
Hypothesis: On top of the free-to-collect questionnaire data (demographics + lifestyle + GP-confirmed
symptoms), adding dietician-derived intake features OR pathology-derived serum features will improve the
model's ability to discriminate the five diagnostic classes.

Question: Which of the two add-on data sources is the better use of insurer spend - a dietician FFQ or a
pathology panel? This is the headline business decision framed in the EDA notebook.

We also want to find the sklearn model family that performs best on this tabular 5-class imbalanced problem,
before investing in hyperparameter tuning in experiment 2.

Why this is worthwhile: by running a like-for-like model shootout across THREE feature configurations we can
isolate the marginal value of each data source (dietician vs. labs) rather than conflating them into a single
'rich data' arm. This directly answers the insurer's funding question.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# My experiment expectations for Experiment 1 are:
experiment_expectations = """
Expected outcomes (ordered by likelihood):

Scenario 1 (most likely): adding serum biomarkers lifts macro F1 by more than adding dietary intake does,
  because a clinical serum value is closer to the disease state than a self-report intake proxy.
  Recommendation in this case: labs are the better spend, subject to turnaround-time caveats.

Scenario 2: intake features alone capture most of the signal, because the causal chain is
  low intake -> low serum -> disease, so intake is a leading indicator. Adding labs on top
  gives marginal uplift.
  Recommendation: the cheaper dietician FFQ is sufficient; labs not worth the spend.

Scenario 3: both add roughly equivalent lift over the questionnaire-only baseline, and neither
  dominates. Recommendation: dietician FFQ wins on cost (both are cheap in Australia, but FFQ has
  no turnaround delay - supports same-day triage).

Target: a macro F1 of at least 0.6 for the questionnaire-only arm (our triage baseline), and >=0.8
for the winning full-data arm. If even the full-data arm cannot beat 0.8, the feature quality of this
dataset is a limiting factor and the final report should reflect that.

Regarding model family: I expect HistGradientBoosting or ExtraTrees to win on macro F1. LogisticRegression
should be competitive if biomarkers drive the prediction (near-linear cut-offs). KNN and GaussianNB should
lag.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown]
# ---
# ## C. Data Understanding

# %%
# Do not modify this code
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
y_train = y_train.squeeze()
y_val   = y_val.squeeze()
y_test  = y_test.squeeze()

# LabelEncoder mapping from the Preparation notebook (alphabetical):
label_names = ["Anemia", "Healthy", "Night_Blindness", "Rickets_Osteomalacia", "Scurvy"]

print(f"Train: {len(X_train):>5} rows x {X_train.shape[1]} cols")
print(f"Val:   {len(X_val):>5} rows")
print(f"Test:  {len(X_test):>5} rows")
print(f"\nTrain class distribution:")
display(
    y_train.value_counts().rename(lambda i: label_names[i]).rename_axis("class").to_frame("count")
    .assign(share=lambda d: (d["count"] / d["count"].sum()).round(3))
)


# %% [markdown]
# ---
# ## D. Feature Selection - three data-availability configurations
#
# Three feature sets corresponding to the three EDA-defined data regimes. I filter the column list of
# `X_train` (which already contains one-hot encoded categoricals, scaled numerics, and symptom flags).

# %%
# Columns we want to isolate as the two optional paid data-collection pathways.
# This lets the experiment answer the insurer's actual business choice:
# questionnaire only, questionnaire + dietician FFQ, or questionnaire + serum tests.
intake_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
]
serum_cols = [
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]

all_cols = X_train.columns.tolist()
cfg_A = [c for c in all_cols if c not in intake_cols + serum_cols]   # questionnaire only
cfg_B = [c for c in all_cols if c not in serum_cols]                  # + intake
cfg_C = [c for c in all_cols if c not in intake_cols]                 # + serum

configs = {
    "A_questionnaire": cfg_A,
    "B_plus_intake":   cfg_B,
    "C_plus_serum":    cfg_C,
}

print("Feature counts per config:")
for name, cols in configs.items():
    print(f"  {name:<18} {len(cols):>3} features")

# Sanity: cfg_A + serum = cfg_C minus intake duplication; make sure intake/serum are distinct add-ons
assert set(cfg_B) - set(cfg_A) == set(intake_cols)
assert set(cfg_C) - set(cfg_A) == set(serum_cols)

# %% [markdown]
# ---
# ## E. Data Preparation
#
# The Preparation notebook already produced encoded/scaled train/val/test splits, so no further
# transformations are applied in this experiment. Each model below is trained on the feature subset
# corresponding to its configuration.

# %%
# My data preparation explanation is:
data_preparation_explanations = """
No additional data preparation is applied in this experiment. The features were already encoded and
scaled in the Preparation notebook. Experiment-specific feature selection is done by column-subsetting
X_train / X_val / X_test to match each of the three configurations A, B, C.
"""
# (No print_tile for this - the template expects E.1/E.2/E.3 but we have nothing to transform here.)


# %% [markdown]
# ---
# ## F. Feature Engineering
#
# No additional feature engineering in this experiment. `is_australian` was already created in the
# Preparation notebook. Experiment 2 will consider further engineering after seeing which
# configuration wins here.

# %% [markdown]
# ---
# ## G. Train Machine Learning Model

# %% [markdown]
# ### G.1 Import Algorithm

# %%
# Define the models to compare.
models = {
    "LogReg":       LogisticRegression(multi_class="multinomial", class_weight="balanced",
                                       max_iter=2000, solver="lbfgs", random_state=42),
    "GaussianNB":   GaussianNB(),
    "KNN":          KNeighborsClassifier(n_neighbors=25, weights="distance"),
    "RandomForest": RandomForestClassifier(n_estimators=400, class_weight="balanced",
                                           min_samples_leaf=3, n_jobs=-1, random_state=42),
    "ExtraTrees":   ExtraTreesClassifier(n_estimators=400, class_weight="balanced",
                                         min_samples_leaf=3, n_jobs=-1, random_state=42),
    "HistGB":       HistGradientBoostingClassifier(max_iter=300, learning_rate=0.1,
                                                   class_weight="balanced", random_state=42),
}



# %%
# My algorithm selection explanation is:
algorithm_selection_explanations = """
Six sklearn algorithms chosen to span model families and give a diverse first read on the problem:

  - LogisticRegression (multinomial, class_weight='balanced'): linear baseline. Interpretable.
    Competitive whenever the disease is near-linearly separable in biomarker space (expected for
    serum cut-offs). Also the gold standard against which all non-linear models must justify
    themselves.
  - GaussianNB: extreme-simplicity baseline (feature independence assumed). Tells us how much the
    more complex models are actually buying.
  - KNeighborsClassifier: non-parametric, completely different bias from linear or trees. If KNN
    is competitive, the problem is dominated by local structure in feature space.
  - RandomForestClassifier: standard tree-ensemble benchmark; robust to mixed data.
  - ExtraTreesClassifier: variance of RF with more random splitting; interesting head-to-head
    comparison with RF.
  - HistGradientBoostingClassifier: sklearn's modern gradient-boosting. Usually the single best
    sklearn model on tabular data of this size. Handles imbalance via class_weight.

All tree / linear models use class_weight='balanced' to mitigate the 4.6% / 3.0% rare-class imbalance
without resampling. Resampling is deliberately left to later experiments so the initial comparison is
clean.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### G.2 Set Hyperparameters
#
# This experiment is an *algorithm selection and baseline hyperparameter initialisation* run.
# The primary goal is to pick the best-performing (model x feature config) pair before investing
# in a full hyperparameter search in experiment 2. Each model is initialised with literature-informed
# sensible defaults (see below) rather than sklearn's bare defaults, which are not calibrated for
# imbalanced tabular data at ~5k rows.

# %%
# My hyperparameter selection explanation is:
hyperparameters_selection_explanations = """
Hyperparameters are initialised from literature-informed defaults appropriate to this dataset:

  - n_estimators=400 for RF / ExtraTrees: Breiman (2001) shows diminishing returns past ~200-400 trees
    for datasets of this size; 400 stabilises OOB error without excessive compute.
  - min_samples_leaf=3: light regularisation to prevent single-sample leaves and reduce variance on
    the rare classes (~150 Night_Blindness, ~100 Scurvy training samples).
  - HistGB max_iter=300, learning_rate=0.1: conservative gradient boosting schedule following the
    recommendation in Chen & Guestrin (2016) that learning rate and n_estimators should be tuned
    jointly; 300 iterations at 0.1 is a standard initialisation point.
  - LogReg max_iter=2000: lbfgs convergence on scaled multinomial data with balanced classes
    typically requires 500-2000 iterations.
  - KNN n_neighbors=25, weights='distance': distance weighting reduces the one-hot sparsity
    problem; 25 neighbours balances bias-variance for ~3,500 training samples.

All tree / linear models use class_weight='balanced' to mitigate the 4.6% / 3.0% rare-class
imbalance without resampling. A focused hyperparameter search on the winning model family is
deferred to experiment 2, where RandomizedSearchCV with StratifiedKFold will be applied.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)


# %% [markdown]
# ### G.3 Fit Model
#
# Loop over every (model, configuration) pair. For each, fit on train, predict on val, record metrics.

# %%
def evaluate_preds(y_true, y_pred):
    """Return the metric bundle used for every model/config comparison row."""
    return {
        "accuracy":          accuracy_score(y_true, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred),
        "macro_f1":          f1_score(y_true, y_pred, average="macro", zero_division=0),
        "weighted_f1":       f1_score(y_true, y_pred, average="weighted", zero_division=0),
        "recall_night_blindness": recall_score(y_true, y_pred, average=None,
                                               labels=range(len(label_names)), zero_division=0)[label_names.index("Night_Blindness")],
        "recall_scurvy":          recall_score(y_true, y_pred, average=None,
                                               labels=range(len(label_names)), zero_division=0)[label_names.index("Scurvy")],
    }

# ---- Rule-based baseline (reproduced here so its metrics appear alongside the ML runs) ----
# Keeping the heuristic in the same results table makes the "is ML better than simple clinical rules?"
# question explicit instead of burying the baseline in a separate notebook.
def rule_based_baseline_predict(X: pd.DataFrame) -> np.ndarray:
    label_to_id = {n: i for i, n in enumerate(label_names)}
    preds = np.full(len(X), fill_value=label_to_id["Anemia"], dtype=int)
    assigned = np.zeros(len(X), dtype=bool)
    def apply_rule(mask, class_name):
        nonlocal preds, assigned
        effective = mask.to_numpy() & ~assigned
        preds[effective] = label_to_id[class_name]
        assigned[effective] = True
    # Rule order matters: later rules cannot overwrite a case already assigned above.
    apply_rule(X["symptoms_count"] == 0,                                                   "Healthy")
    apply_rule((X["Peripheral neuropathy"] == 1) & (X["has_muscle_weakness"] == 0),        "Anemia")
    apply_rule(X["has_bone_pain"] == 1,                                                    "Rickets_Osteomalacia")
    apply_rule(X["has_night_blindness"] == 1,                                              "Night_Blindness")
    apply_rule(X["has_fatigue"] == 1,                                                      "Scurvy")
    return preds

rows = []

# Baseline row - feature-config-independent (only uses symptom columns, present in every config)
y_pred_train_bl = rule_based_baseline_predict(X_train)
y_pred_val_bl   = rule_based_baseline_predict(X_val)
metrics_tr = evaluate_preds(y_train, y_pred_train_bl)
metrics_vl = evaluate_preds(y_val,   y_pred_val_bl)
rows.append({
    "config": "baseline",
    "model":  "baseline",
    "fit_time_s": 0.0,
    "train_macro_f1":    round(metrics_tr["macro_f1"], 3),
    "val_macro_f1":      round(metrics_vl["macro_f1"], 3),
    "val_bal_acc":       round(metrics_vl["balanced_accuracy"], 3),
    "val_accuracy":      round(metrics_vl["accuracy"], 3),
    "val_recall_NB":     round(metrics_vl["recall_night_blindness"], 3),
    "val_recall_Scurvy": round(metrics_vl["recall_scurvy"], 3),
})

for cfg_name, cols in configs.items():
    # Slice once per configuration so every model sees the same train/validation data in that arm.
    Xtr = X_train[cols]
    Xvl = X_val[cols]
    for mdl_name, mdl in models.items():
        t0 = time.time()
        mdl.fit(Xtr, y_train)
        fit_time = time.time() - t0
        y_pred_train = mdl.predict(Xtr)
        y_pred_val   = mdl.predict(Xvl)
        metrics_tr = evaluate_preds(y_train, y_pred_train)
        metrics_vl = evaluate_preds(y_val,   y_pred_val)
        rows.append({
            "config": cfg_name,
            "model":  mdl_name,
            "fit_time_s": round(fit_time, 2),
            "train_macro_f1":    round(metrics_tr["macro_f1"], 3),
            "val_macro_f1":      round(metrics_vl["macro_f1"], 3),
            "val_bal_acc":       round(metrics_vl["balanced_accuracy"], 3),
            "val_accuracy":      round(metrics_vl["accuracy"], 3),
            "val_recall_NB":     round(metrics_vl["recall_night_blindness"], 3),
            "val_recall_Scurvy": round(metrics_vl["recall_scurvy"], 3),
        })

results = pd.DataFrame(rows)


# %% [markdown]
# ### G.4 Model Technical Performance

# %%
# Display this checkpoint so the notebook output records the intermediate result.
print("=== Full results (sorted by validation macro F1) ===")
results_sorted = results.sort_values("val_macro_f1", ascending=False).reset_index(drop=True)
display(results_sorted)



# %%
# Build a compact summary table for comparing the current result.
# `idxmax` keeps the single best validation row within each configuration.
print("\n=== Best model per configuration ===")
best_per_cfg = results.loc[results.groupby("config")["val_macro_f1"].idxmax()].reset_index(drop=True)
display(best_per_cfg)



# %%
# Display this checkpoint so the notebook output records the intermediate result.
baseline_f1 = results[results["model"] == "baseline"]["val_macro_f1"].iloc[0]
print("\n=== Macro F1 matrix (rows=model, cols=config) ===")
print(f"Rule-based baseline val macro F1: {baseline_f1:.3f}")
matrix = (
    results[results["model"] != "baseline"]
    .pivot(index="model", columns="config", values="val_macro_f1")
    .round(3)
)
display(matrix)



# %%
# Chart the matrix for the write-up; baseline shown as a red dashed reference line.
chart_df = results[results["model"] != "baseline"].copy()

bars = (
    alt.Chart(chart_df)
    .mark_bar()
    .encode(
        x=alt.X("model:N", sort=list(models.keys()), title="Model"),
        y=alt.Y("val_macro_f1:Q", title="Validation macro F1", scale=alt.Scale(domain=[0, 1])),
        color=alt.Color("config:N", title="Feature config",
                        scale=alt.Scale(range=["#4e79a7", "#f28e2b", "#59a14f"])),
        xOffset=alt.XOffset("config:N"),
        tooltip=["config:N", "model:N",
                 alt.Tooltip("val_macro_f1:Q", format=".3f"),
                 alt.Tooltip("val_bal_acc:Q", format=".3f"),
                 alt.Tooltip("val_recall_NB:Q", format=".3f"),
                 alt.Tooltip("val_recall_Scurvy:Q", format=".3f")],
    )
)

baseline_rule = (
    alt.Chart(pd.DataFrame({"y": [baseline_f1], "label": [f"Baseline {baseline_f1:.3f}"]}))
    .mark_rule(color="red", strokeDash=[6, 3], strokeWidth=2)
    .encode(
        y=alt.Y("y:Q"),
        tooltip=[alt.Tooltip("label:N", title="Rule-based baseline")],
    )
)

baseline_text = (
    alt.Chart(pd.DataFrame({"y": [baseline_f1], "label": [f"Baseline {baseline_f1:.3f}"]}))
    .mark_text(align="right", dx=-4, dy=-8, color="red", fontSize=11)
    .encode(
        y=alt.Y("y:Q"),
        x=alt.value(550),
        text=alt.Text("label:N"),
    )
)

chart = (
    (bars + baseline_rule + baseline_text)
    .properties(width=550, height=350, title="Experiment 1: model x feature-config shootout")
)
display(chart)


# %%
# Pull out the single winner for experiment 2 (exclude the rule-based baseline row from model choice)
model_results_sorted = results_sorted[results_sorted["model"] != "RuleBased"].reset_index(drop=True)
winner = model_results_sorted.iloc[0]
print(f"Winner: model={winner['model']} config={winner['config']}  val_macro_f1={winner['val_macro_f1']}")

# %%
# Fit winner on full train; compute validation and test predictions.
winner_model  = models[winner["model"]]
winner_cols   = configs[winner["config"]]
winner_model.fit(X_train[winner_cols], y_train)
y_pred_val_w  = winner_model.predict(X_val[winner_cols])
y_pred_test_w = winner_model.predict(X_test[winner_cols])

# %%
# Winner — Validation
val_metrics = evaluate_preds(y_val, y_pred_val_w)
print(f"Winner: {winner['model']} / {winner['config']}")
print("\nValidation metrics:")
for k, v in val_metrics.items():
    print(f"  {k:<30}  {v:.3f}")
per_class_val = pd.DataFrame({
    "precision": precision_score(y_val, y_pred_val_w, average=None, labels=range(len(label_names)), zero_division=0),
    "recall":    recall_score(y_val, y_pred_val_w, average=None, labels=range(len(label_names)), zero_division=0),
    "f1":        f1_score(y_val, y_pred_val_w, average=None, labels=range(len(label_names)), zero_division=0),
    "support":   pd.Series(y_val).value_counts().reindex(range(len(label_names))).fillna(0).astype(int).values,
}, index=label_names).round(3)
print("\nPer-class precision / recall / F1 (validation):")
display(per_class_val)
cm_val = confusion_matrix(y_val, y_pred_val_w, labels=range(len(label_names)))
display(plot_confusion_matrix(cm_val, label_names, title=f"Validation — {winner['model']} / {winner['config']}"))

# %%
# Winner — Test (sanity check only, do not tune against test)
test_metrics = evaluate_preds(y_test, y_pred_test_w)
print("\nWinner test-split metrics (sanity check only, do not tune against test):")
for k, v in test_metrics.items():
    print(f"  {k:<30}  {v:.3f}")
per_class_test = pd.DataFrame({
    "precision": precision_score(y_test, y_pred_test_w, average=None, labels=range(len(label_names)), zero_division=0),
    "recall":    recall_score(y_test, y_pred_test_w, average=None, labels=range(len(label_names)), zero_division=0),
    "f1":        f1_score(y_test, y_pred_test_w, average=None, labels=range(len(label_names)), zero_division=0),
    "support":   pd.Series(y_test).value_counts().reindex(range(len(label_names))).fillna(0).astype(int).values,
}, index=label_names).round(3)
print("\nPer-class precision / recall / F1 (test):")
display(per_class_test)
cm_test = confusion_matrix(y_test, y_pred_test_w, labels=range(len(label_names)))
display(plot_confusion_matrix(cm_test, label_names, title=f"Test — {winner['model']} / {winner['config']}"))


# %%
# My model performance explanation is:
model_performance_explanations = """
Results (validation macro F1, best model per configuration):
  Baseline (rule-based, symptoms only) .. 0.446
  A) questionnaire only ................ 0.606  (ExtraTrees)
  B) + dietician intake ................ 0.788  (HistGB and RandomForest tied)
  C) + pathology serum ................. 0.621  (ExtraTrees)

Overall winner: config B (intake) with RandomForest AND HistGB tied at val macro F1 = 0.788
(test macro F1 of the winner ~0.82) - a 2x improvement over the baseline's 0.446.

Key observations:
  - RandomForest and HistGB are tied on val macro F1 at 0.788. RF has a smaller overfit gap
    (train 0.97 vs HistGB 1.00) and trains faster (~1.5s vs ~4s), which makes it the cleaner
    default for experiment 2. HistGB should still be carried forward as a second candidate -
    with regularisation / early stopping it may overtake RF on the rare classes.
  - LogReg reaches 0.610 on config B - competitive with the tree ensembles on the basic config,
    useful if interpretability is required for clinical deployment.
  - KNN collapses on all configs (0.43-0.45) - curse of dimensionality from 46-54 one-hot features.
  - GaussianNB sits at ~0.55 - its feature-independence assumption is clearly violated here.

Confusion matrix of the winner shows the hardest separations are Night_Blindness vs. the majority
classes (still the lowest per-class recall at 0.46 on val, 0.62 on test) and some Rickets getting
pushed into Anemia. These are concentrated error patterns rather than uniform noise, suggesting
targeted feature engineering in experiment 2 could lift the rare-class recall further.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### G.5 Business Impact from Current Model Performance

# %%
# My business impact explanation is:
business_impacts_explanations = """
Business interpretation:
  delta_intake = val macro F1 (B) - val macro F1 (A) = 0.788 - 0.606 = +0.182
  delta_serum  = val macro F1 (C) - val macro F1 (A) = 0.621 - 0.606 = +0.015

Intake data adds ~12x the discriminative power of serum data in this dataset. Recommendation for the
insurer: fund the dietician FFQ pathway, not the pathology panel. The FFQ is also instant (no 1-3
day turnaround) and compatible with same-day triage during the GP consult.

Rare-class recall confirms the decision:
  Night_Blindness recall: baseline 0.19 -> questionnaire 0.27 -> intake 0.46 -> serum 0.24
  Scurvy recall:          baseline 0.21 -> questionnaire 0.50 -> intake 0.54 -> serum 0.50
Intake lifts the rare classes; serum barely moves them.

Caveat flagged in the EDA: hemoglobin and serum_vitamin_b12 had anomalous distributions in the
synthetic data (hemoglobin did not reflect the clinical anemia cut-off, B12 was near-identical
between anemia and rickets). The weak serum uplift may therefore be a dataset artefact, not a
real-world finding. Any pilot of the dietician-FFQ recommendation must be validated on real
clinical data before Australia-wide rollout. This should be the headline caveat in the final report.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## H. Experiment Outcomes

# %%
# My experiment outcome for Experiment 1 is:
experiment_outcome = """Hypothesis Confirmed (with a twist): a data add-on DOES improve on the
questionnaire baseline, but only intake (delta = +0.18 macro F1) - the serum pathway gave almost
no uplift (delta = +0.015). Winning config: B (intake), with RandomForest and HistGB tied at
val macro F1 = 0.788 (~2x the rule-based baseline's 0.446). RandomForest carries forward as the
preferred default into experiment 2 because of its smaller overfit gap (train 0.97 vs HistGB 1.00)
and faster fit time; HistGB is a second candidate for regularisation-based tuning.
Business recommendation: fund the dietician FFQ pathway, not the pathology panel - subject to
validation on real (non-synthetic) data, because the EDA flagged anomalous serum distributions
(hemoglobin, serum B12) that may be understating the real-world value of labs."""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %% [markdown]
# ### Recommendations for experiment 2
#
# Based on the winning (model, config) pair, experiment 2 should:
#   1. Hyperparameter-tune the winning model (GridSearchCV / RandomizedSearchCV, scoring='f1_macro').
#   2. Compare resampling strategies (SMOTE on train only) against class_weight='balanced' for the
#      rare classes.
#   3. Report whether a simpler model (e.g. LogReg) within 1-2 points of the winner should be preferred
#      on interpretability grounds for a clinical-setting deployment.

# %% [markdown]
# ---
# ## References
#
# - Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5-32.
# - Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of KDD 2016*.
# - Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why tree-based models still outperform deep
#   learning on tabular data. *Advances in Neural Information Processing Systems, 35*.
# - Australian Institute of Health and Welfare (AIHW). (2022). *The health of Aboriginal and Torres
#   Strait Islander peoples*. AIHW.

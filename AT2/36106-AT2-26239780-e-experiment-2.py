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
# # **Experiment 2 - Hyperparameter Tuning of RF & ExtraTrees on Configs B and D**
#
# Experiment 1 identified RandomForest and HistGB (tied at val macro F1 = 0.788) on config B
# (questionnaire + intake) as the best models, with serum adding almost no value. This experiment
# asks two follow-up questions:
#
# 1. **Can hyperparameter tuning push RF / ExtraTrees materially beyond 0.788?**
# 2. **Does adding serum ON TOP of intake (new config D = intake + serum) change the story once
#    the models are properly tuned?**
#
# Scope: 2 models (RandomForest, ExtraTrees) x 2 configs (B = + intake, D = + intake + serum) = 4 runs.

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

from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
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
experiment_id = "2"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
# My experiment hypothesis for Experiment 2 is:
experiment_hypothesis = """
Hypothesis: Hyperparameter tuning of RandomForest and ExtraTrees will materially improve validation
macro F1 over the experiment-1 baseline of 0.788 (RF default config B). Specifically, reducing
overfitting via max_depth / min_samples_leaf and increasing n_estimators should lift rare-class recall.

Secondary question: when both models are properly tuned, does adding serum features ON TOP of intake
(config D = intake + serum) change the conclusion from experiment 1 (serum irrelevant)? Tuning may
unlock subtle serum signal that default-hyperparameter runs missed.

Why worthwhile: experiment 1 used defaults. Before recommending the intake-only pathway to the
insurer we must confirm the conclusion holds after a proper tuning sweep, otherwise the business
decision could be overturned by a better-tuned model that benefits from serum.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# My experiment expectations for Experiment 2 are:
experiment_expectations = """
Expected outcomes:

1. Tuning lifts val macro F1 by 0.01-0.04 over defaults. Material but not transformative - tree
   ensembles are reasonably robust to their defaults on tabular data of this size.
2. Best hyperparameters for both RF and ExtraTrees likely involve:
     - n_estimators ~ 400-800 (more trees stabilise the rare-class recall)
     - max_depth in 12-20 range (or None, with regularisation via min_samples_leaf)
     - min_samples_leaf 2-5 (reduce pure single-row leaves)
     - max_features 'sqrt' (default) or 0.3-0.5 (more decorrelation)
3. Adding serum on top of intake will NOT meaningfully change the macro F1 - the experiment-1
   finding stands. If it does move (delta > 0.02), the original conclusion must be revisited.
4. ExtraTrees may catch up or overtake RF after tuning because its additional randomness is
   easier to tune to the sweet spot.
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
# y values arrive as one-column dataframes; squeeze converts them to Series for sklearn.
y_train = y_train.squeeze()
y_val   = y_val.squeeze()
y_test  = y_test.squeeze()

label_names = ["Anemia", "Healthy", "Night_Blindness", "Rickets_Osteomalacia", "Scurvy"]

print(f"Train: {len(X_train):>5} x {X_train.shape[1]}")
print(f"Val:   {len(X_val):>5}")
print(f"Test:  {len(X_test):>5}")



# %% [markdown]
# ---
# ## D. Feature Selection
#
# Two configurations, both include intake; one also includes serum.

# %%
intake_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
]
serum_cols = [
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]

all_cols = X_train.columns.tolist()
cfg_B = [c for c in all_cols if c not in serum_cols]   # questionnaire + intake (no serum)
cfg_D = all_cols.copy()                                 # questionnaire + intake + serum (everything)

configs = {
    "B_plus_intake":         cfg_B,
    "D_plus_intake_serum":   cfg_D,
}

print("Feature counts per config:")
for name, cols in configs.items():
    print(f"  {name:<25} {len(cols):>3} features")

assert set(cfg_D) - set(cfg_B) == set(serum_cols)

# %% [markdown]
# ---
# ## E. Data Preparation
#
# No additional data preparation is applied here. The preparation notebook already produced encoded
# and scaled splits. Each tuning run subsets X_train / X_val / X_test to the relevant config columns.

# %% [markdown]
# ---
# ## F. Feature Engineering
#
# ### F.1 Intake Completeness Flag
#
# A single engineered feature is added to capture whether a patient has any missing intake measurements.
# All 8 intake columns were clipped to >= 0 in the preparation notebook, but the StandardScaler may
# have pushed zero-intake values to unusual scale positions. An explicit `has_any_zero_intake` flag
# surfaces this as an explicit signal.

# %%
import sklearn.preprocessing  # already loaded via sklearn.ensemble; ensure available

for split_name, X_split in [("train", None), ("val", None), ("test", None)]:
    pass  # placeholder - feature is added below after reload

# Add to each split: 1 if any intake column is exactly 0 (pre-scaling zero = no reported intake)
_zero_threshold = 0.0  # post-scaling threshold; 0 after StandardScaler means original was at the mean (rare)
# Instead use the raw intake column names to flag patients whose scaled value is below -2 (i.e. very low intake)
intake_flag_col = "low_intake_count"
for df_split, split_label in [(X_train, "train"), (X_val, "val"), (X_test, "test")]:
    intake_present = [c for c in intake_cols if c in df_split.columns]
    df_split[intake_flag_col] = (df_split[intake_present] < -1.5).sum(axis=1)

print(f"Added feature '{intake_flag_col}' - count of intake columns with z-score < -1.5 (very low intake).")
print(f"Train distribution:\n{X_train[intake_flag_col].value_counts().sort_index()}")

# Update config column lists to include the new feature
all_cols = X_train.columns.tolist()
cfg_B = [c for c in all_cols if c not in serum_cols]
cfg_D = all_cols.copy()
configs = {
    "B_plus_intake":         cfg_B,
    "D_plus_intake_serum":   cfg_D,
}

# %%
# My feature engineering explanation is:
feature_engineering_1_explanations = """
A single engineered feature is created: 'low_intake_count', the number of intake columns with a
standardised z-score below -1.5 (i.e. very low dietary intake relative to the training population).
This captures a 'multi-deficiency burden' signal that a patient with three simultaneously low
intakes is more likely to be in a disease state than one with a single low intake. It is a
simple count that is invariant to which specific intakes are low, acting as a data-quality and
severity indicator for the dietary assessment.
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
# n_jobs=1 on the model so RandomizedSearchCV can fully own the cores (avoids
# nested-parallelism oversubscription with sklearn's loky backend).
models = {
    "RandomForest": RandomForestClassifier(random_state=42, n_jobs=1),
    "ExtraTrees":   ExtraTreesClassifier(random_state=42, n_jobs=1),
}

# %%
# My algorithm selection explanation is:
algorithm_selection_explanations = """
Two algorithms carried forward from experiment 1:
  - RandomForestClassifier - the experiment-1 winner (tied). Smaller overfit gap than HistGB.
  - ExtraTreesClassifier - close behind in experiment 1. Extra randomness may benefit from tuning.
HistGB was dropped from tuning here because its hyperparameter surface is different (learning rate,
max_iter, max_leaf_nodes) and deserves its own experiment if RF/ET saturate.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### G.2 Set Hyperparameters
#
# Same search space for both models (they share almost all knobs). `RandomizedSearchCV` with 40
# samples, `cv=3` stratified folds, scoring = `f1_macro`. 40 * 3 = 120 fits per (model, config),
# 4 cases = 480 fits total, typically ~10-15 minutes on 8 cores.

# %%
# Search broad model settings on validation-friendly cross-validation folds.
param_distribution = {
    "n_estimators":      [200, 400, 600, 800, 1000],
    "max_depth":         [None, 8, 12, 16, 20, 30],
    "min_samples_leaf":  [1, 2, 3, 5, 7, 10],
    "min_samples_split": [2, 5, 10, 20],
    "max_features":      ["sqrt", "log2", 0.3, 0.5, 0.7],
    "class_weight":      ["balanced", "balanced_subsample"],
    "criterion":         ["gini", "entropy"],
}

n_iter_search   = 40
cv_splits       = 3
cv              = StratifiedKFold(n_splits=cv_splits, shuffle=True, random_state=42)



# %%
# My hyperparameter selection explanation is:
hyperparameters_selection_explanations = """
Search space covers the main axes of RF / ExtraTrees regularisation and capacity:
  - n_estimators: 200-1000. More trees usually help until diminishing returns; tested at 200 intervals.
  - max_depth: None or 8-30. None allows trees to grow to purity (overfit risk); finite depths
    act as a regulariser.
  - min_samples_leaf: 1-10. Larger values prevent single-row leaves; helps generalisation but may
    hurt rare-class recall.
  - min_samples_split: 2-20. Similar effect to min_samples_leaf.
  - max_features: 'sqrt' (default), 'log2', 0.3, 0.5, 0.7. Controls tree decorrelation.
  - class_weight: 'balanced' or 'balanced_subsample'. Both rebalance the rare classes.
  - criterion: gini vs entropy. Small effect usually; included for completeness.

RandomizedSearchCV with 40 samples gives a decent coverage of the 8,640-point grid without full
enumeration. Stratified 3-fold CV preserves the rare-class proportions in each fold.
Scoring = f1_macro to match the primary metric from the EDA business objective.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)


# %% [markdown]
# ### G.3 Fit Model
#
# Loop over (model, config), run RandomizedSearchCV on the training split only, then evaluate the
# best estimator on validation.

# %%
def evaluate_on(Xs, y, estimator):
    """Score one fitted estimator on one split using the experiment's comparison metrics."""
    pred = estimator.predict(Xs)
    return {
        "accuracy":          accuracy_score(y, pred),
        "balanced_accuracy": balanced_accuracy_score(y, pred),
        "macro_f1":          f1_score(y, pred, average="macro", zero_division=0),
        "recall_NB":         recall_score(y, pred, average=None,
                                          labels=range(len(label_names)), zero_division=0)[label_names.index("Night_Blindness")],
        "recall_Scurvy":     recall_score(y, pred, average=None,
                                          labels=range(len(label_names)), zero_division=0)[label_names.index("Scurvy")],
    }

tuned_results = []
best_estimators = {}  # (model_name, cfg_name) -> fitted best estimator

for mdl_name, base_mdl in models.items():
    for cfg_name, cols in configs.items():
        print(f"\n>>> Tuning {mdl_name} on {cfg_name} ...")
        # Validation is held out here; RandomizedSearchCV only sees the training split via CV.
        Xtr = X_train[cols]
        Xvl = X_val[cols]
        t0 = time.time()
        search = RandomizedSearchCV(
            estimator=base_mdl,
            param_distributions=param_distribution,
            n_iter=n_iter_search,
            cv=cv,
            scoring="f1_macro",
            n_jobs=-1,
            random_state=42,
            refit=True,
            verbose=0,
        )
        search.fit(Xtr, y_train)
        elapsed = time.time() - t0

        # `best_estimator_` is already refit on the full training split using the winning params.
        best_est = search.best_estimator_
        best_estimators[(mdl_name, cfg_name)] = best_est

        val_m = evaluate_on(Xvl, y_val, best_est)

        tuned_results.append({
            "model":          mdl_name,
            "config":         cfg_name,
            "cv_macro_f1":    round(search.best_score_, 3),
            "val_macro_f1":   round(val_m["macro_f1"], 3),
            "val_bal_acc":    round(val_m["balanced_accuracy"], 3),
            "val_accuracy":   round(val_m["accuracy"], 3),
            "val_recall_NB":  round(val_m["recall_NB"], 3),
            "val_recall_Scurvy": round(val_m["recall_Scurvy"], 3),
            "tuning_time_s":  round(elapsed, 1),
            **{f"bp_{k}": v for k, v in search.best_params_.items()},
        })
        print(f"    CV best F1 = {search.best_score_:.3f}  |  Val F1 = {val_m['macro_f1']:.3f}  "
              f"({elapsed:.0f}s)")

tuned_df = pd.DataFrame(tuned_results)


# %% [markdown]
# ### G.4 Model Technical Performance

# %%
# Display this checkpoint so the notebook output records the intermediate result.
print("=== Tuning results (4 cases) ===")
display(tuned_df.sort_values("val_macro_f1", ascending=False).reset_index(drop=True))



# %%
# Display this checkpoint so the notebook output records the intermediate result.
print("\n=== Best hyperparameters per (model, config) ===")
hp_cols = [c for c in tuned_df.columns if c.startswith("bp_")]
best_hp = tuned_df[["model", "config", "cv_macro_f1", "val_macro_f1"] + hp_cols].copy()
best_hp.columns = [c.replace("bp_", "") for c in best_hp.columns]
display(best_hp)



# %%
# Comparison vs experiment-1 defaults (hard-coded from experiment-1 results)
exp1_ref = pd.DataFrame([
    {"model": "RandomForest", "config": "B_plus_intake",       "exp1_val_macro_f1": 0.788},
    {"model": "RandomForest", "config": "D_plus_intake_serum", "exp1_val_macro_f1": None},  # not tested in exp1
    {"model": "ExtraTrees",   "config": "B_plus_intake",       "exp1_val_macro_f1": 0.647},
    {"model": "ExtraTrees",   "config": "D_plus_intake_serum", "exp1_val_macro_f1": None},  # not tested in exp1
])
comparison = tuned_df.merge(exp1_ref, on=["model", "config"], how="left")
comparison["delta_vs_exp1"] = (comparison["val_macro_f1"] - comparison["exp1_val_macro_f1"]).round(3)
print("\n=== Tuned vs experiment-1 default ===")
display(comparison[["model", "config", "val_macro_f1", "exp1_val_macro_f1", "delta_vs_exp1"]])

# %%
# Winner selection: choose the single operating candidate to carry forward into experiment 3.
# Validation macro F1 remains the primary criterion because it matches the business objective.
winner = tuned_df.sort_values("val_macro_f1", ascending=False).iloc[0]
print(f"\nWinner: {winner['model']} on {winner['config']}  "
      f"val_macro_f1 = {winner['val_macro_f1']}  (cv_macro_f1 = {winner['cv_macro_f1']})")

# %%
# Compute winner predictions on validation and test.
winner_est = best_estimators[(winner["model"], winner["config"])]
winner_cols = configs[winner["config"]]
y_pred_val_w  = winner_est.predict(X_val[winner_cols])
y_pred_test_w = winner_est.predict(X_test[winner_cols])

# %%
# Winner — Validation
val_m = evaluate_on(X_val[winner_cols], y_val, winner_est)
print(f"\nWinner: {winner['model']} on {winner['config']}")
print("\nValidation metrics:")
for k, v in val_m.items():
    print(f"  {k:<20}  {v:.3f}")
per_class_val = pd.DataFrame({
    "precision": precision_score(y_val, y_pred_val_w, average=None,
                                 labels=range(len(label_names)), zero_division=0),
    "recall":    recall_score(y_val, y_pred_val_w, average=None,
                              labels=range(len(label_names)), zero_division=0),
    "f1":        f1_score(y_val, y_pred_val_w, average=None,
                          labels=range(len(label_names)), zero_division=0),
    "support":   pd.Series(y_val).value_counts().reindex(range(len(label_names))).fillna(0).astype(int).values,
}, index=label_names).round(3)
print("\nWinner per-class precision / recall / F1 (validation):")
display(per_class_val)
cm = confusion_matrix(y_val, y_pred_val_w, labels=range(len(label_names)))
display(plot_confusion_matrix(cm, label_names, title="Validation — winner model"))

# %%
# Winner — Test (sanity check only, do not tune against test)
test_m = evaluate_on(X_test[winner_cols], y_test, winner_est)
print("\nWinner test-split metrics (sanity check only, do not tune against test):")
for k, v in test_m.items():
    print(f"  {k:<20}  {v:.3f}")
per_class_test = pd.DataFrame({
    "precision": precision_score(y_test, y_pred_test_w, average=None,
                                 labels=range(len(label_names)), zero_division=0),
    "recall":    recall_score(y_test, y_pred_test_w, average=None,
                              labels=range(len(label_names)), zero_division=0),
    "f1":        f1_score(y_test, y_pred_test_w, average=None,
                          labels=range(len(label_names)), zero_division=0),
    "support":   pd.Series(y_test).value_counts().reindex(range(len(label_names))).fillna(0).astype(int).values,
}, index=label_names).round(3)
print("\nWinner per-class precision / recall / F1 (test):")
display(per_class_test)
cm_test = confusion_matrix(y_test, y_pred_test_w, labels=range(len(label_names)))
display(plot_confusion_matrix(cm_test, label_names, title="Test — winner model"))


# %%
# Chart: val macro F1 per (model, config)
chart = (
    alt.Chart(tuned_df)
    .mark_bar()
    .encode(
        x=alt.X("model:N", title="Model"),
        y=alt.Y("val_macro_f1:Q", title="Validation macro F1",
                scale=alt.Scale(zero=False, domain=[0.5, 0.9])),
        color=alt.Color("config:N", title="Feature config"),
        xOffset=alt.XOffset("config:N"),
        tooltip=["model:N", "config:N",
                 alt.Tooltip("val_macro_f1:Q", format=".3f"),
                 alt.Tooltip("cv_macro_f1:Q",  format=".3f"),
                 alt.Tooltip("val_recall_NB:Q", format=".3f"),
                 alt.Tooltip("val_recall_Scurvy:Q", format=".3f")],
    )
    .properties(width=450, height=320, title="Experiment 2: RF & ExtraTrees tuned on configs B & D")
)
display(chart)


# %%
# My model performance explanation is:
model_performance_explanations = """
Results (validation macro F1):
  - RandomForest  B (+intake)         0.809   (tuning delta vs exp1 default: +0.021)
  - RandomForest  D (+intake+serum)   0.788   (delta vs exp1 RF-B default: +0.000)
  - ExtraTrees    B (+intake)         0.711   (delta vs exp1 default:      +0.064)
  - ExtraTrees    D (+intake+serum)   0.708

Winner: RandomForest on config B, val macro F1 = 0.809, CV macro F1 = 0.795. Tuning lifted RF by
~2 macro-F1 points over the experiment-1 default; ET gained more in absolute terms but remains
~10 points behind RF and is not competitive.

Best hyperparameters for both RF winners converged to the same deep-and-large config:
n_estimators=1000 (hitting the top of the grid - a higher ceiling may still help), max_depth=None,
min_samples_leaf=1, min_samples_split=2, max_features=0.7, criterion='entropy',
class_weight='balanced_subsample'. The model wants maximum capacity; the CV signal did not
reward regularisation. ExtraTrees settled on shallower trees (max_depth=12, n_estimators=200,
class_weight='balanced') - its extra randomness prefers less regularisation, but that does not
translate to better validation performance.

Config D does NOT beat config B. RF-B val=0.809 vs RF-D val=0.788 (-0.021); CV narrowly favours
D (+0.001), well inside noise. Serum adds no usable signal once intake is present - the
experiment-1 finding is confirmed under a proper tuning sweep.

Per-class breakdown (RF-B val): Night_Blindness recall = 0.432 and Scurvy recall = 0.667 remain
the drag on macro F1. NB precision/recall and Scurvy precision/recall numbers appear in the
per-class table above. The majority classes (Healthy, Anemia, Rickets) score well; the two rare
classes are the natural lever for experiment 3 (resampling, threshold tuning, or HistGB).

CV-to-val gap is small (< 0.02) on the RF winners - no overfitting; tuning is trustworthy.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### G.5 Business Impact from Current Model Performance

# %%
# My business impact explanation is:
business_impacts_explanations = """
The experiment-1 recommendation to the insurer is confirmed and strengthened: fund the dietician
FFQ pathway (intake questionnaire + symptoms), do NOT fund the serum pathology panel. After a
proper tuning sweep, the best model that uses serum (RF-D = 0.788) is slightly worse on
validation than the best model without serum (RF-B = 0.809). The serum panel therefore buys no
measurable diagnostic accuracy while carrying material cost per patient and logistic friction
(venepuncture, turnaround time).

Deployment candidate: RandomForest with the winning hyperparameters above, trained on config B
(questionnaire + symptoms + intake). Val macro F1 = 0.809, a ~0.36 lift over the rule-based
baseline (0.446). The rare-class recall numbers (Night_Blindness 0.43, Scurvy 0.67) are the
residual risk - patients in those classes are more likely to be missed. Cost-of-error is
unchanged: a false-negative on a deficiency results in a missed intervention and a likely
downstream claim; a false-positive triggers a supplement recommendation or dietician referral,
which is comparatively cheap. Recall therefore remains the priority, and experiment 3 should
target the two rare-class recalls before the model is considered production-ready.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## H. Experiment Outcomes

# %%
# My experiment outcome for Experiment 2 is:
experiment_outcome = """
Partially Confirmed.

  - Tuning lifted val macro F1 from 0.788 to 0.809 (+0.021) on RF-B, within the 0.01-0.04 band
    predicted by the hypothesis. Confirmed.
  - Best hyperparameters went the OPPOSITE direction from the prediction: the winning RF config
    has max_depth=None, min_samples_leaf=1, n_estimators=1000, max_features=0.7 - deeper, larger
    and less regularised than expected. The model wanted more capacity, not more regularisation.
    Rejected.
  - Serum on top of intake does NOT change the story: config D underperforms config B on
    validation (-0.021) after tuning. The experiment-1 finding stands. Confirmed.
  - ExtraTrees did NOT catch up to RF after tuning (0.711 vs 0.809, -0.098). Rejected.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %% [markdown]
# ### Recommendations for experiment 3
#
#   1. If tuning saturated (delta < 0.02): next lever is feature engineering or a different
#      algorithm family. Try HistGB with its own tuned search space, or a small MLP.
#   2. If rare-class recall remains below 0.6: try SMOTE inside a train-only pipeline, or
#      threshold-tune the predict_proba on validation to hit a rare-class recall floor.
#   3. If config D still tied config B: the serum biomarkers are confirmed not useful in this
#      dataset. Final report should name this and the EDA-flagged anomalies as the cause.

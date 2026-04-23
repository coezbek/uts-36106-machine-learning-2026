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
# # **Baseline Notebook**
#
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
# No additional packages used

# %% [markdown]
# ### 0.b Import Packages

# %%
import pandas as pd
import numpy as np
# Altair is a charting library that works well with pandas dataframes.
import altair as alt
from IPython.display import display

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    recall_score,
    precision_score,
    confusion_matrix,
)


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
# ## A. Assess Baseline Model

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Load data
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
# Flatten target frames to 1-D Series
y_train = y_train.squeeze()
y_val   = y_val.squeeze()
y_test  = y_test.squeeze()

# Label mapping from the Preparation notebook's LabelEncoder (alphabetical order).
# 0 -> Anemia, 1 -> Healthy, 2 -> Night_Blindness, 3 -> Rickets_Osteomalacia, 4 -> Scurvy
label_names = ["Anemia", "Healthy", "Night_Blindness", "Rickets_Osteomalacia", "Scurvy"]
label_to_id = {n: i for i, n in enumerate(label_names)}

print(f"Train: {len(X_train):>5} rows, Val: {len(X_val):>4} rows, Test: {len(X_test):>4} rows")
print("Train class distribution:")
display(
    y_train.value_counts().rename(lambda i: label_names[i]).rename_axis("class").to_frame("count").assign(
        share=lambda d: (d["count"] / d["count"].sum()).round(3)
    )
)


# %% [markdown]
# ### A.1 Generate Predictions with Baseline Model
#
# I use a **rule-based baseline** grounded in the symptom signals surfaced in the EDA. It is only marginally
# more work than predicting the mode but it gives every class a chance of being predicted (not just Healthy),
# so it provides a much more informative floor for the later ML models to beat.
#
# Rule cascade (applied in order, first match wins):
#
# | Order | Rule                             | Prediction            | Why                                                                 |
# |-------|----------------------------------|-----------------------|---------------------------------------------------------------------|
# | 1     | `symptoms_count == 0`            | Healthy               | EDA: healthy patients cluster at 0 symptoms, disease patients >=1.   |
# | 2     | `Peripheral neuropathy == 1` AND `has_muscle_weakness == 0` | Anemia   | B12-deficiency anemia produces neuropathy. Excluding muscle weakness routes Rickets/Osteomalacia patients (who often show BOTH) to the has_bone_pain rule below. |
# | 3     | `has_bone_pain == 1`             | Rickets_Osteomalacia  | Diffuse bone pain is a hallmark of osteomalacia.                    |
# | 4     | `has_night_blindness == 1`       | Night_Blindness       | Pathognomonic symptom of vitamin A deficiency.                      |
# | 5     | `has_fatigue == 1`               | Scurvy                | Weak rule - fatigue is nonspecific. Flagged for improvement.        |
# | 6     | fallback                          | Anemia                | Mode of the disease classes (~30% prior).                           |

# %%
def rule_based_baseline(X: pd.DataFrame) -> np.ndarray:
    """Apply the rule cascade and return integer class predictions."""
    preds = np.full(len(X), fill_value=label_to_id["Anemia"], dtype=int)  # fallback
    assigned = np.zeros(len(X), dtype=bool)

    def apply_rule(mask: pd.Series, class_name: str):
        nonlocal preds, assigned
        effective = mask.to_numpy() & ~assigned
        preds[effective] = label_to_id[class_name]
        assigned[effective] = True

    # Rules in priority order
    apply_rule(X["symptoms_count"] == 0,       "Healthy")
    apply_rule((X["Peripheral neuropathy"] == 1) & (X["has_muscle_weakness"] == 0), "Anemia")
    apply_rule(X["has_bone_pain"] == 1,         "Rickets_Osteomalacia")
    apply_rule(X["has_night_blindness"] == 1,   "Night_Blindness")
    apply_rule(X["has_fatigue"] == 1,           "Scurvy")
    # Anything left keeps the 'Anemia' fallback
    return preds

y_pred_train = rule_based_baseline(X_train)
y_pred_val   = rule_based_baseline(X_val)
y_pred_test  = rule_based_baseline(X_test)

print("Baseline predictions generated on train / val / test.")


# %% [markdown]
# ### A.2 Selection of Performance Metrics
#
# The target has five classes with severe imbalance (Night_Blindness 4.6%, Scurvy 3.0%). **Plain accuracy is
# misleading** here - a model that always predicts Healthy would score ~36%, and a model that always predicts
# Healthy or Anemia would score ~66%, while completely missing both rare diseases. I therefore report a set
# of metrics that make the rare-class behaviour visible:
#
# - **Accuracy** - reported for context / reference only.
# - **Balanced accuracy** - unweighted mean of per-class recall. Treats rare and common classes equally.
# - **Macro F1** - unweighted mean of per-class F1. Penalises both missed rare-class positives *and*
#   over-predicting the majority.
# - **Per-class recall and precision** - shows exactly where the model fails for each disease.
# - **Confusion matrix** - shows *which* classes get confused with which.

# %%
# Convert predictions into confusion-matrix counts for error analysis.
def evaluate(y_true, y_pred, split_name: str):
    acc  = accuracy_score(y_true, y_pred)
    bacc = balanced_accuracy_score(y_true, y_pred)
    f1m  = f1_score(y_true, y_pred, average="macro", zero_division=0)
    f1w  = f1_score(y_true, y_pred, average="weighted", zero_division=0)

    print(f"\n=== {split_name} ===")
    print(f"  accuracy:           {acc:.3f}")
    print(f"  balanced accuracy:  {bacc:.3f}")
    print(f"  macro F1:           {f1m:.3f}")
    print(f"  weighted F1:        {f1w:.3f}")

    print("\n  Per-class recall / precision / F1:")
    recalls    = recall_score(y_true, y_pred, average=None, labels=range(len(label_names)), zero_division=0)
    precisions = precision_score(y_true, y_pred, average=None, labels=range(len(label_names)), zero_division=0)
    f1s        = f1_score(y_true, y_pred, average=None, labels=range(len(label_names)), zero_division=0)
    per_class = pd.DataFrame({
        "recall":    recalls,
        "precision": precisions,
        "f1":        f1s,
    }, index=label_names).round(3)
    display(per_class)

    cm = confusion_matrix(y_true, y_pred, labels=range(len(label_names)))
    display(plot_confusion_matrix(cm, label_names, title=f"Confusion matrix — {split_name}"))
    return {"accuracy": acc, "balanced_accuracy": bacc, "macro_f1": f1m, "weighted_f1": f1w}



# %%
# My performance metrics explanation is:
performance_metrics_explanations = """
The target has 5 classes and is heavily imbalanced (Night_Blindness 4.6%, Scurvy 3.0%, others 25-36%).
Plain accuracy is misleading here - a model predicting only the two majority classes would already score
around 66% while missing the two rare diseases entirely. The business risk is precisely in those rare
classes (missing a genuine deficiency diagnosis), so the metrics must expose per-class performance.

I report:
  - accuracy (context only),
  - balanced accuracy (unweighted mean of per-class recall) - treats rare and common classes equally,
  - macro F1 (unweighted mean of per-class F1) - penalises both missed rare positives and majority-class
    over-prediction,
  - per-class recall / precision / F1 - shows exactly where the model fails for each disease,
  - confusion matrix - shows which classes get confused with which.

The primary metric for model selection is **macro F1**, with per-class recall as a secondary check to ensure
the rare classes are actually being recognised.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='performance_metrics_explanations', value=performance_metrics_explanations)

# %% [markdown]
# ### A.3 Baseline Model Performance

# %%
# Build a compact summary table for comparing the current result.
results = {
    "train": evaluate(y_train, y_pred_train, "Train"),
    "val":   evaluate(y_val,   y_pred_val,   "Validation"),
    "test":  evaluate(y_test,  y_pred_test,  "Test"),
}

summary = pd.DataFrame(results).T.round(3)
print("\n=== Summary across splits ===")
display(summary)



# %%
# My baseline performance explanation is:
baseline_performance_explanations = """
The rule-based baseline is built from EDA-derived clinical priors. It applies 5 rules in order
(symptoms_count==0 -> Healthy; neuropathy -> Anemia; bone pain -> Rickets; night blindness -> Night_Blindness;
fatigue -> Scurvy) and falls back to Anemia (disease-class mode) otherwise.

Interpretation of the metrics:
  - Accuracy is intentionally not the headline: a 'predict Healthy + Anemia only' model would already reach
    roughly 66%.
  - Balanced accuracy and macro F1 are the primary indicators because they weight every class equally and
    penalise ignoring the rare Night_Blindness and Scurvy classes.
  - Per-class recall on Night_Blindness should be high (has_night_blindness is pathognomonic) while Scurvy
    recall is expected to be weaker (fatigue is nonspecific - a better rule would use has_bleeding_gums,
    which is the specific clinical sign of scurvy; this is an obvious improvement for experiment 1).
  - Train, validation and test performance should be very similar because the baseline is deterministic and
    has no fitted parameters - any large gap would point to a data-split problem, not overfitting.

Every ML model in the experiment notebooks must beat this baseline (especially on macro F1 and rare-class
recall) to be considered useful.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='baseline_performance_explanations', value=baseline_performance_explanations)

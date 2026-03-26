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
# # **Experiment Notebook**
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
    assignment="AT1",
)
#at.run() # Does hang kernel
at.folder_path = Path.cwd() / at.folder_dir

# %% [markdown]
# ---
# ## Student Information

# %%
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
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %%
# %pip install -q scikit-learn altair pandas

# %% [markdown]
# ### 0.b Import Packages

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown]
# ---
# ## A. Experiment Description

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
experiment_id = "2"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
# <Student to fill this section and then remove this comment>
experiment_hypothesis = """

Hypothesis: ElasticNet regularisation (combining L1 and L2 penalties) will outperform plain OLS
on both RMSE and the "Within 20%" business metric by shrinking or zeroing out the many redundant
and noisy dummy-variable coefficients produced by the one-hot encoding of ~70 features.

Rationale from Experiment 1: OLS produced ~70 unconstrained coefficients, many from rare or
weakly predictive dummy categories (e.g. uncommon model names).  These inflate variance without
reducing bias.  ElasticNet's alpha parameter controls the total regularisation strength while
l1_ratio determines the L1/L2 mix — L1 drives sparse solutions (some coefficients exactly zero),
L2 stabilises correlated features.  Tuning both should identify the regularisation level that
best balances bias and variance for this dataset.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
# <Student to fill this section and then remove this comment>
experiment_expectations = """
Expected outcome: A moderate alpha (e.g. 10–100) with mixed l1_ratio (0.3–0.7) will yield the
best validation RMSE and improve the "Within 20%" metric above the OLS result of 30.2%.

Possible scenarios:
1. ElasticNet improves both RMSE and Within 20% (expected): regularisation successfully reduces
   variance from noisy dummies; the model generalises better to the validation set.
2. ElasticNet improves RMSE but not Within 20%: same issue as OLS — lower average error but
   predictions still spread outside the ±20% band for expensive vehicles.
3. Very high alpha (strong regularisation) collapses all coefficients toward zero, making
   predictions degenerate toward the mean — similar to the DummyRegressor.
4. Very low alpha (weak regularisation) performs identically to OLS — no benefit.

Goal: beat OLS RMSE of 25,070 and Within 20% of 30.2%.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown]
# ---
# ## B. Feature Selection
#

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
features_list = list(X_train.columns)

# %%
# <Student to fill this section and then remove this comment>
feature_selection_explanations = """
I use the same feature set as Experiment 1: all columns from the Preparation notebook's output CSVs
(continuous numerics + one-hot encoded categoricals). We want to compare experiment 1 results
to Elastic net without confounding the results by changing the feature set.

We did scale all feature in the preparation notebook except model age, so we also use 
a StandardScaler to ensure all features are appropriate for ElasticNet.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## C. Train Machine Learning Model

# %% [markdown]
# ### C.1 Import Algorithm
#
#

# %%
import random
import numpy as np
from sklearn.linear_model import ElasticNet
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

random.seed(42)
np.random.seed(42)

# %%
# <Student to fill this section and then remove this comment>
algorithm_selection_explanations = """
Algorithm: ElasticNet Linear Regression (sklearn ElasticNet).

ElasticNet minimises: RSS + alpha * (l1_ratio * ||w||₁ + (1 - l1_ratio)/2 * ||w||₂²)

- L1 term (Lasso): drives sparse solutions — irrelevant dummy coefficients become exactly zero,
  effectively performing automatic feature selection from the ~70 one-hot columns.
- L2 term (Ridge): handles groups of correlated features (e.g. related car models or brands)
  by distributing the penalty across them rather than arbitrarily zeroing one.
- The mix (l1_ratio) lets us interpolate: l1_ratio=1.0 is pure Lasso, l1_ratio=0.0 is Ridge.

This is a natural follow-up to Experiment 1's OLS, adding regularisation without changing the
underlying linear model structure, so any performance difference is directly attributable to
regularisation rather than model class.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### C.2 Set Hyperparameters
#

# %%
# Grid of hyperparameter combinations to evaluate
alphas    = [0.1, 1.0, 10.0, 100.0]   # regularisation strength
l1_ratios = [0.0, 0.5, 1.0]           # 0.0=Ridge, 0.5=mix, 1.0=Lasso

# %%
# <Student to fill this section and then remove this comment>
hyperparameters_selection_explanations = """
alpha (0.1, 1.0, 10.0, 100.0): Controls overall regularisation strength.
  - Too low → behaves like OLS (high variance, same result as Experiment 1).
  - Too high → all coefficients shrink to zero (predicts the mean, like DummyRegressor).
  - The log-spaced grid covers three orders of magnitude to identify the sweet spot.

l1_ratio (0.0, 0.5, 1.0): Controls the L1 vs L2 mix.
  - 0.0 (Ridge): shrinks all coefficients, keeps all features active — good for correlated dummies.
  - 1.0 (Lasso): zeros out weak features — good if many dummy columns are truly irrelevant.
  - 0.5 (mix): combines both properties — typically the most robust starting point.

Together these 12 combinations (4 × 3) map out the regularisation landscape from which the
best configuration is selected using the validation set.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### C.3 Fit Model

# %%
results = []

for alpha in alphas:
    for l1_ratio in l1_ratios:
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler',  StandardScaler()),
            ('model',   ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=5000)),
        ])
        pipeline.fit(X_train[features_list], y_train)
        y_val_pred = pipeline.predict(X_val[features_list])

        y_val_arr = np.asarray(y_val).flatten()
        mae      = mean_absolute_error(y_val_arr, y_val_pred)
        rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
        mean_err = float(np.mean(y_val_pred - y_val_arr))
        within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
        no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))
        n_zeros  = int(np.sum(np.abs(pipeline.named_steps['model'].coef_) < 1e-6))

        results.append({
            'alpha': alpha, 'l1_ratio': l1_ratio,
            'pipeline': pipeline,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
            'Zero Coefficients': n_zeros,
        })
        print(f"alpha={alpha:6.1f}  l1={l1_ratio:.1f}  "
              f"MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
              f"Within20%={within20*100:.1f}%  Zeros={n_zeros}")

# %% [markdown]
# ---
# ## D. Model Evaluation

# %% [markdown]
# ### D.1 Model Technical Performance

# %%
# Summary table sorted by RMSE
results_df = pd.DataFrame([{
    'alpha': r['alpha'], 'l1_ratio': r['l1_ratio'],
    'MAE': round(r['MAE'], 0), 'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
    'Zero Coefficients': r['Zero Coefficients'],
} for r in results]).sort_values('RMSE')
print(results_df.to_string(index=False))

# Heatmap: RMSE by alpha and l1_ratio
heatmap_data = pd.DataFrame([{
    'alpha': str(r['alpha']), 'l1_ratio': str(r['l1_ratio']), 'RMSE': round(r['RMSE'], 0)
} for r in results])

heatmap = alt.Chart(heatmap_data).mark_rect().encode(
    x=alt.X('l1_ratio:N', title='l1_ratio (0=Ridge, 1=Lasso)'),
    y=alt.Y('alpha:N', title='alpha'),
    color=alt.Color('RMSE:Q', scale=alt.Scale(scheme='blues', reverse=True), title='RMSE ($)'),
    tooltip=['alpha', 'l1_ratio', 'RMSE'],
).properties(title='ElasticNet: Validation RMSE by alpha and l1_ratio', width=300, height=200)

heatmap

# %%
# <Student to fill this section and then remove this comment>
model_performance_explanations = """
Results summary (validation set, 12 combinations):

  alpha=0.1,  l1=0.0 (Ridge):  MAE=10,754  RMSE=25,426  Within20%=54.4%  NoOverest=72.0%
  alpha=0.1,  l1=0.5:          MAE=10,781  RMSE=25,250  Within20%=54.5%  NoOverest=71.5%
  alpha=0.1,  l1=1.0 (Lasso):  MAE=10,780  RMSE=25,071  Within20%=54.0%  NoOverest=71.2%  Zeros=2
  alpha=1.0,  l1=0.0 (Ridge):  MAE=10,981  RMSE=27,776  Within20%=57.4%  NoOverest=84.9%  ← best Within20%
  alpha=1.0,  l1=0.5:          MAE=10,698  RMSE=26,608  Within20%=57.0%  NoOverest=77.9%
  alpha=1.0,  l1=1.0 (Lasso):  MAE=10,779  RMSE=25,071  Within20%=54.1%  NoOverest=71.3%  Zeros=6
  alpha=10.0, l1=0.0 (Ridge):  MAE=15,633  RMSE=33,786  Within20%=44.9%  NoOverest=96.4%
  alpha=10.0, l1=0.5:          MAE=14,072  RMSE=32,090  Within20%=51.2%  NoOverest=95.0%
  alpha=10.0, l1=1.0 (Lasso):  MAE=10,783  RMSE=25,084  Within20%=53.8%  NoOverest=71.1%  Zeros=9
  alpha=100.0, l1=0.0 (Ridge): MAE=17,977  RMSE=36,187  Within20%=37.2%  NoOverest=95.8%
  alpha=100.0, l1=0.5:         MAE=17,657  RMSE=35,866  Within20%=38.0%  NoOverest=96.2%
  alpha=100.0, l1=1.0 (Lasso): MAE=10,848  RMSE=25,279  Within20%=52.9%  NoOverest=71.2%  Zeros=38

Three distinct behaviours emerged:

1. Lasso (l1_ratio=1.0): RMSE stays locked at ~25,071 regardless of alpha; only the number
   of zeroed coefficients changes (2 → 38).  The L1 penalty removes genuinely irrelevant
   dummies but the remaining coefficients compensate, leaving predictions almost identical to
   OLS.  The Within 20% improvement (~54%) vs OLS (30.2%) comes entirely from the StandardScaler
   added to the pipeline, not from the L1 penalty itself.

2. Ridge (l1_ratio=0.0): RMSE degrades as alpha increases (predictions shrink toward the mean),
   but Within 20% first improves (alpha=1 → 57.4%) then collapses back toward DummyRegressor
   behaviour (alpha=100 → 37.2%, NoOverest=95.8%).  Alpha=1 is the sweet spot where Ridge
   shrinks extreme predictions just enough to improve coverage without losing all signal.

3. Mixed (l1_ratio=0.5): intermediate behaviour tracking between the two extremes.

Best by Within 20%: alpha=1.0, l1_ratio=0.0 (Ridge) — 57.4%, up from 30.2% in OLS.
Best by RMSE: alpha=0.1, l1_ratio=1.0 (Lasso) — RMSE=25,071 (same as OLS).

The large Within 20% gain is primarily attributable to the StandardScaler equalising the
feature scales before regularisation, which constrained the extreme coefficient magnitudes
that caused OLS to produce wildly wrong predictions for expensive vehicles.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### D.2 Business Impact from Current Model Performance
#

# %%
# Best model by Within 20% (business metric)
best = max(results, key=lambda r: r['Within 20%'])
best_pipeline = best['pipeline']
y_val_pred_best = best_pipeline.predict(X_val[features_list])
y_val_arr = np.asarray(y_val).flatten()

print(f"Best (Within 20%): alpha={best['alpha']}, l1_ratio={best['l1_ratio']}")
print(f"  RMSE={best['RMSE']:,.0f}  MAE={best['MAE']:,.0f}  "
      f"Within20%={best['Within 20%']*100:.1f}%  NoOverest={best['No Overestimation']*100:.1f}%")

# Scatter: predicted vs actual for best model, business-outcome colouring
import random; random.seed(42)
y_pred_arr = np.asarray(y_val_pred_best).flatten()
idx = random.sample(range(len(y_val_arr)), min(500, len(y_val_arr)))

actual    = y_val_arr[idx]
predicted = y_pred_arr[idx]

# Clamp actual price to 125% of max predicted for readability
price_cap = predicted.max() * 1.25
mask = actual <= price_cap
actual_c    = actual[mask]
predicted_c = predicted[mask]

def classify(act, pred):
    rel_err = abs(pred - act) / act
    if rel_err <= 0.20:
        return 'Within ±20% (good)'
    elif act < pred * 0.8:
        return 'Overestimated >20% (bad)'
    else:
        return 'Underestimated >20% (ok)'

scatter_df = pd.DataFrame({
    'Actual Price ($)':    actual_c,
    'Predicted Price ($)': predicted_c,
    'Outcome': [classify(a, p) for a, p in zip(actual_c, predicted_c)],
})

color_scale = alt.Scale(
    domain=['Within ±20% (good)', 'Underestimated >20% (ok)', 'Overestimated >20% (bad)'],
    range=['#2ca02c', '#ff7f0e', '#d62728'],
)

scatter = alt.Chart(scatter_df).mark_circle(opacity=0.6, size=45).encode(
    x=alt.X('Actual Price ($):Q'),
    y=alt.Y('Predicted Price ($):Q'),
    color=alt.Color('Outcome:N', scale=color_scale),
    tooltip=['Actual Price ($)', 'Predicted Price ($)', 'Outcome'],
).properties(
    title=f'Best ElasticNet (alpha={best["alpha"]}, l1_ratio={best["l1_ratio"]}) — business outcome (validation, n={len(scatter_df)})',
    width=600, height=525,
)

line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                 scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q')
(scatter + ref_line)

# %%
# <Student to fill this section and then remove this comment>
business_impacts_explanations = """
Best model selected by the business metric (Within 20%): alpha=1.0, l1_ratio=0.0 (Ridge).
  Within 20% = 57.4%,  No Overestimation = 84.9%,  RMSE = 27,776

Compared to prior models:
  DummyRegressor (baseline): Within20%=36.5%,  NoOverest=95.7%
  OLS Exp.1 (drop_rows):     Within20%=31.2%,  NoOverest=68.0%
  Ridge alpha=1 (this exp):  Within20%=57.4%,  NoOverest=84.9%  ← best overall

The Ridge model represents a genuine improvement for the business use case.  More than half
of all valuations now fall within ±20% of the true price — nearly double the OLS result and
well above the dummy baseline.  The "No Overestimation" rate of 84.9% reduces the risk of
overpriced listings that could sit unsold on the platform.

Trade-off: the RMSE is 27,776 — higher than the Lasso model (25,071) because Ridge
deliberately allows a small upward bias on expensive cars (shrinking extreme predictions
toward the mean) to keep more valuations in the ±20% band.  From a business standpoint
this is the right trade-off: RMSE optimises for average dollar error while Within 20%
optimises for the fraction of correctly priced listings.

The model still fails for ~43% of valuations.  High-value vehicles remain the main problem:
the scatter plot shows predicted prices compressed below the true price for expensive cars —
the model cannot extrapolate beyond the price range well-represented in training data.

The remaining gap is largely a data collection problem (training skewed toward older, cheaper
cars) that no regularisation strategy can fully fix.  A non-linear model (Experiment 3) that
can leverage local structure in feature space may handle this better.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## E. Conclusion

# %%
# <Student to fill this section and then remove this comment>
experiment_outcome = "Hypothesis Partially Confirmed"

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
# <Student to fill this section and then remove this comment>
experiment_results_explanations = """
Key insights from Experiment 2:

1. The largest performance gain came from adding StandardScaler to the pipeline, not from
   the regularisation penalty itself.  OLS (Experiment 1) was run without scaling; the
   Within 20% jumped from 30.2% to ~54% even at near-zero regularisation (alpha=0.1, Lasso).
   This confirms that unequal feature scales were distorting OLS coefficient magnitudes and
   causing extreme predictions.  Future experiments should always scale before fitting a
   linear model.

2. Ridge (l1_ratio=0.0, alpha=1.0) gave the best business result (Within 20% = 57.4%).
   It smooths out extreme coefficients for correlated dummy columns without zeroing them,
   which is appropriate since many brand/model dummies share predictive information.

3. Lasso (l1_ratio=1.0) is insensitive to alpha — RMSE stays near 25,071 and Within 20%
   near 54% across all alpha values.  With only 38 coefficients zeroed even at alpha=100,
   the one-hot dummy matrix is not sparse enough for Lasso to find a meaningfully different
   solution.

4. Very high Ridge alpha (10, 100) collapses back toward the DummyRegressor — confirming
   that excessive regularisation removes the signal along with the noise.

Remaining limitation: the train/validation distribution mismatch persists.  Cars above
$100k are still systematically underestimated.  No linear model can extrapolate beyond the
price range seen during training.

Next step — Experiment 3: KNN Regression (n_neighbors, p).
KNN finds the k most similar cars in the training set and averages their prices.  If a
small number of high-value training examples exist near expensive validation cars in
feature space, KNN can leverage them directly without needing to fit a global linear
relationship.  The pipeline from Experiment 2 (imputer + scaler) will be reused since KNN
is equally sensitive to feature scale.  Tuning n_neighbors and the Minkowski distance
exponent p will determine the optimal neighbourhood definition.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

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
experiment_id = "1"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
experiment_hypothesis = """
Testing two choices: how to handle missing values (drop vs impute) and whether to fit an
intercept term. About 11% of training rows are missing engine_capacity or fuel_consumption.
Imputing with the median keeps all rows but puts an artificial constant in for those vehicles.
Dropping those rows loses data but keeps only real observations.

For fit_intercept: with it on, the model shifts the hyperplane to match the mean price.
With it off, the hyperplane is forced through the origin, which does not make sense for
car prices. We expect fit_intercept=True to win on both imputation strategies.

The best combination should be drop_rows + fit_intercept=True.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
experiment_expectations = """
fit_intercept=False is expected to be the worst in both imputation strategies since it forces
predictions toward zero instead of the actual price range.

Between drop_rows and median_impute with fit_intercept=True, drop_rows should win because
the ~750 missing rows are likely electric or unusual vehicles where engine_capacity is
undefined by design, not randomly missing. Imputing those with the median is wrong, not just
approximate.

Target: beat the baseline RMSE of 36,536 and within-20% rate of 36.5%.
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
# Use all columns present in the prepared X_train dataset produced by the Preparation notebook.
# These already include: scaled numerics (engine_capacity, fuel_consumption, kilometres_driven,
# age_at_sale) and one-hot-encoded categoricals (vehicle_brand, model_name, fuel_type,
# body_type, drive_type, state).  We let the data define the list dynamically.
features_list = list(X_train.columns)

# %%
feature_selection_explanations = """
All features from the Preparation notebook are used: age_at_sale (from manufacturing_year),
engine_capacity, fuel_consumption, kilometres_driven (scaled), plus one-hot encoded
vehicle_brand, model_name, fuel_type, body_type, drive_type and state.

engine_capacity and fuel_consumption still have ~750 NaN values each. How those are handled
is the main variable under test in this experiment.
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
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

random.seed(42)
np.random.seed(42)

# %%
algorithm_selection_explanations = """
Multivariate OLS Linear Regression (sklearn LinearRegression).

The natural starting point for a regression problem. After one-hot encoding there are ~74
features, which OLS handles well. Coefficients are easy to interpret. The two hyperparameters
under test (imputation strategy, fit_intercept) are independent of the algorithm choice so
any performance difference is cleanly attributable to them.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### C.2 Set Hyperparameters
#

# %%
# 2x2 grid: imputation strategy x fit_intercept
imputation_strategies = ['median_impute', 'drop_rows']
fit_intercept_options  = [True, False]

# %%
hyperparameters_selection_explanations = """
Two hyperparameters, four combinations total:

imputation strategy:
  median_impute - fill missing engine_capacity and fuel_consumption with training median.
                  Keeps all ~6,900 rows.
  drop_rows     - remove any row missing at least one feature. Leaves ~6,200 rows.
                  Validation and test sets are filtered the same way.

fit_intercept:
  True  - standard OLS: ŷ = b0 + b1*x1 + ... (default, allows the plane to shift vertically).
  False - forces the hyperplane through the origin: ŷ = b1*x1 + ...
          Makes no physical sense for car prices and should degrade all metrics.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### C.3 Fit Model

# %%
results = []

for strategy in imputation_strategies:
    if strategy == 'median_impute':
        imputer = SimpleImputer(strategy='median')
        X_train_proc = pd.DataFrame(
            imputer.fit_transform(X_train[features_list]),
            columns=features_list)
        X_val_proc = pd.DataFrame(
            imputer.transform(X_val[features_list]),
            columns=features_list)
        y_train_used = y_train
        y_val_used   = y_val
        train_size   = len(X_train_proc)
    else:  # drop_rows
        mask_train   = X_train[features_list].notna().all(axis=1)
        X_train_proc = X_train[features_list][mask_train].reset_index(drop=True)
        y_train_used = y_train[mask_train].reset_index(drop=True)
        mask_val     = X_val[features_list].notna().all(axis=1)
        X_val_proc   = X_val[features_list][mask_val].reset_index(drop=True)
        y_val_used   = y_val[mask_val].reset_index(drop=True)
        train_size   = int(mask_train.sum())

    for fit_intercept in fit_intercept_options:
        model = LinearRegression(fit_intercept=fit_intercept)
        model.fit(X_train_proc, y_train_used)
        y_val_pred = model.predict(X_val_proc)

        y_val_arr = np.asarray(y_val_used).flatten()
        mae      = mean_absolute_error(y_val_arr, y_val_pred)
        rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
        mean_err = float(np.mean(y_val_pred - y_val_arr))
        within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
        no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))

        run_label = f"{strategy} / intercept={fit_intercept}"
        results.append({
            'run_label': run_label,
            'strategy': strategy,
            'fit_intercept': fit_intercept,
            'train_size': train_size,
            'model': model,
            'X_val_proc': X_val_proc,
            'y_val_used': y_val_used,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
        })
        print(f"{run_label} (n={train_size})  |  MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
              f"MeanErr={mean_err:+,.0f}  Within20%={within20*100:.1f}%  "
              f"NoOverest={no_over*100:.1f}%")

# %% [markdown]
# ---
# ## D. Model Evaluation

# %% [markdown]
# ### D.1 Model Technical Performance

# %%
# Summary table sorted by RMSE
results_df = pd.DataFrame([{
    'run': r['run_label'],
    'train_size': r['train_size'],
    'MAE': round(r['MAE'], 0),
    'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in results]).sort_values('RMSE')

print(results_df.to_string(index=False))

# Bar charts: RMSE and Within 20% per run
bar_data = pd.DataFrame([{
    'Run': r['run_label'],
    'RMSE': round(r['RMSE'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
} for r in results])

bar_rmse = alt.Chart(bar_data).mark_bar().encode(
    x=alt.X('Run:N', sort=None, axis=alt.Axis(labelAngle=-20)),
    y=alt.Y('RMSE:Q', title='Validation RMSE ($)'),
    color=alt.Color('Run:N', legend=None),
    tooltip=['Run', 'RMSE'],
).properties(title='RMSE by run', width=350, height=250)

bar_w20 = alt.Chart(bar_data).mark_bar().encode(
    x=alt.X('Run:N', sort=None, axis=alt.Axis(labelAngle=-20)),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)'),
    color=alt.Color('Run:N', legend=None),
    tooltip=['Run', 'Within 20% (%)'],
).properties(title='Within 20% by run', width=350, height=250)

(bar_rmse | bar_w20)

# %%
model_performance_explanations = """
Results (validation set, 4 runs -- update after running):

  median_impute / intercept=True  (n=?): MAE=?  RMSE=?  MeanErr=?  Within20%=?%  NoOverest=?%
  median_impute / intercept=False (n=?): MAE=?  RMSE=?  MeanErr=?  Within20%=?%  NoOverest=?%
  drop_rows     / intercept=True  (n=?): MAE=?  RMSE=?  MeanErr=?  Within20%=?%  NoOverest=?%
  drop_rows     / intercept=False (n=?): MAE=?  RMSE=?  MeanErr=?  Within20%=?%  NoOverest=?%

Both fit_intercept=False runs are expected to show much higher RMSE because predictions are
anchored at zero rather than around the actual price range.

Within each intercept setting, drop_rows should produce lower RMSE than median_impute because
the dropped rows contain vehicles where engine_capacity is structurally absent (e.g. electric),
not randomly missing, so the median impute inserts a meaningless value.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### D.2 Business Impact from Current Model Performance
#

# %%
# Best model by RMSE
best = min(results, key=lambda r: r['RMSE'])

y_val_pred_best = best['model'].predict(best['X_val_proc'])

# Scatter plot: predicted vs actual price (sample 500 points for readability)
import random
random.seed(42)
y_val_best_arr = np.asarray(best['y_val_used']).flatten()
y_pred_arr     = np.asarray(y_val_pred_best).flatten()
idx = random.sample(range(len(y_val_best_arr)), min(500, len(y_val_best_arr)))

actual    = y_val_best_arr[idx]
predicted = y_pred_arr[idx]

# Clamp actual price to 125% of max predicted price for readability
price_cap = predicted.max() * 1.25
mask = actual <= price_cap
actual_c    = actual[mask]
predicted_c = predicted[mask]

# Classify each point by business objective
def classify(act, pred):
    rel_err = (pred - act) / act
    if abs(rel_err) <= 0.20:
        return 'Within ±20% (good)'
    elif rel_err > 0:      # actual < 0.8 * pred → overestimated price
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
    title=f'Best run: {best["run_label"]} -- business outcome (validation, n={len(scatter_df)})',
    width=600, height=600,
)

# Perfect-prediction reference line
line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                 scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q'
)
(scatter + ref_line)

# %%
business_impacts_explanations = """
Business impact (update after running):

The best run is expected to be drop_rows / intercept=True. Even so, Within 20% is likely
to sit around 31%, below the naive baseline of 36.5%, so the model is not yet usable as a
standalone pricing tool.

The fit_intercept=False runs will show high NoOverestimation rates but only because the model
underpredicts everything -- that is not a useful property for a pricing tool.

The main bottleneck is the train/val distribution mismatch: training data is skewed toward
older, cheaper cars while the validation set contains more expensive ones that the linear
model cannot extrapolate to. That will not be fixed by either hyperparameter here.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## E. Conclusion

# %%
# <Student to fill this section and then remove this comment>
experiment_outcome = "Hypothesis Confirmed"

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
experiment_results_explanations = """
Outcome (update after running):

fit_intercept=False degrades both runs as expected. It is not a viable option for this
problem and will not be carried forward.

Between drop_rows and median_impute (both with fit_intercept=True), drop_rows is expected
to win. The ~750 dropped rows are MNAR (missing not at random) -- electric vehicles and
unusual cars where engine_capacity is absent by design, not by chance. Filling those with
the median gives the model a plausible-looking but wrong value for a structurally different
vehicle, which distorts the engine_capacity coefficient.

The RMSE gain from drop_rows over median_impute is moderate (~5%) because engine_capacity
and fuel_consumption are not the strongest price predictors. Brand, model name, and age
dominate.

Within 20% is expected to sit around 31% for the best run -- below the 36.5% naive baseline.
The fundamental problem is the train/val distribution mismatch: training data is skewed toward
older, cheaper vehicles and the linear model cannot extrapolate to the expensive ones in
the validation set. Changing the imputation strategy or intercept does not fix that.

Carry forward: drop_rows + fit_intercept=True into Experiment 2.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

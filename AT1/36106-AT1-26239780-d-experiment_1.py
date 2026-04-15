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
In addition to the prescribed experiment (fit_intercept is true or false) for the LinearRegression model, I would like 
to explore the impact of dropping the rows with NA data or filling their values with the median.

Pre-experiment tests how to handle the ~750 rows with missing engine_capacity or
fuel_consumption values (~11% of training data). The two strategies are:
  - median_impute: fill missing values with the training median (keeps all rows)
  - drop_rows: remove rows with any missing feature (loses data, keeps only real observations)

Main Experiment: Based on the results of the pre-experiment, I will continue all following experiments with
either dropped or imputed data and progress to testing which value of fit_intercept (True or False) produces
better RMSE and business outcomes.

Both experiments will further our understanding how well suited linear regression is to our
problem. MLS is an easy algorithm to apply with few hyperparameters to consider, 
so it is a good starting point for us here.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)
alt.renderers.enable('png')

# %%
experiment_expectations = """

Pre-experiment: I don't really have hypothesis which will perform better. I could imagine that median imputing helps us to 
see more varied data, while engine capacity and fuel consumption aren't so important and can be 
replaced with average values.

Main Experiment: My Hypothesis is that fit_intercept=True will produce lower RMSE because car prices are never zero.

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

print (f"Features used for training: {features_list}")

# %%
feature_selection_explanations = """
All features from the Preparation notebook are used: age_at_sale (from manufacturing_year),
engine_capacity, fuel_consumption, kilometres_driven (scaled), plus one-hot encoded
vehicle_brand, model_name, fuel_type, body_type, drive_type and state.

engine_capacity and fuel_consumption still have ~750 NaN values each. How those are handled
is the central question of the Pre-experiment.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## C. Train Machine Learning Model

# %% [markdown]
# ### C.1 Import Algorithm and Define Metrics
#

# %%
import random
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

random.seed(42)
np.random.seed(42)


# %%
# Metric helpers — identical to Baseline notebook
def mean_error(y_true, y_pred):
    y_true = np.asarray(y_true).flatten()
    y_pred = np.asarray(y_pred).flatten()
    return np.mean(y_pred - y_true)

def within_20pct(y_true, y_pred):
    y_true = np.asarray(y_true).flatten()
    y_pred = np.asarray(y_pred).flatten()
    return np.mean(np.abs(y_pred - y_true) / np.abs(y_true) <= 0.20)

def no_overestimation(y_true, y_pred):
    y_true = np.asarray(y_true).flatten()
    y_pred = np.asarray(y_pred).flatten()
    return np.mean(y_true >= y_pred * 0.8)

def print_metrics(label, y_true, y_pred, n_train):
    rmse  = root_mean_squared_error(y_true, y_pred)
    mae   = mean_absolute_error(y_true, y_pred)
    me    = mean_error(y_true, y_pred)
    w20   = within_20pct(y_true, y_pred)
    noov  = no_overestimation(y_true, y_pred)
    print(f"--- {label} (n_train={n_train}) ---")
    print(f"Validation RMSE: {rmse:.1f}")
    print(f"Validation MAE: {mae:.1f}")
    print(f"Validation Mean Error: {me:.1f}")
    print(f"Fulfillment of business objective (within 20%): {w20*100:.1f}%")
    print(f"Fulfillment of business objective (no overestimation): {noov*100:.1f}%")
    return {'label': label, 'n_train': n_train,
            'RMSE': rmse, 'MAE': mae, 'Mean Error': me,
            'Within 20% (%)': w20 * 100, 'No Overestimation (%)': noov * 100}


# %%
algorithm_selection_explanations = """
Multivariate Linear Regression (sklearn LinearRegression) was chosen as a classical regression algorithm to minimize least squares error.

The natural starting point for a regression problem. After one-hot encoding there are ~74
features, which MLS should be able to handle.

Both hyperparameters under test in this experiment (imputation strategy, fit_intercept) are
independent of the algorithm choice, so any performance difference is cleanly attributable
to those choices rather than to model complexity.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### C.2 Set Hyperparameters
#

# %%
hyperparameters_selection_explanations = """
Pre-experiment: Both models use `fit_intercept=True` (standard MLS). The only variable is how
missing `engine_capacity` and `fuel_consumption` values are handled:

  median_impute — fill missing engine_capacity and fuel_consumption with the training median.
  drop_rows — remove rows with any missing feature (loses data, keeps only real observations)

Main-experiment: Both models use the winning imputation strategy from the pre-experiment (expected: drop_rows). 
The only variable is the `fit_intercept` hyperparameter of LinearRegression.

  fit_intercept=False - The model will be a linear regression through the origin (no bias term).
  
  fit_intercept=True - MLS will try to find an intercept term (b0 = bias) 

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %%
results_1a = []

# --- median_impute ---
imputer = SimpleImputer(strategy='median')
X_train_impute = pd.DataFrame(
    imputer.fit_transform(X_train[features_list]), columns=features_list)
X_val_impute   = pd.DataFrame(
    imputer.transform(X_val[features_list]), columns=features_list)
y_train_impute = y_train
y_val_impute   = y_val

model_impute = LinearRegression(fit_intercept=True)
model_impute.fit(X_train_impute, y_train_impute)
y_pred_impute = model_impute.predict(X_val_impute)
results_1a.append(print_metrics('median_impute', y_val_impute, y_pred_impute,
                                 len(X_train_impute)))

# --- drop_rows ---
mask_train = X_train[features_list].notna().all(axis=1)
X_train_drop = X_train[features_list][mask_train].reset_index(drop=True)
y_train_drop = y_train[mask_train].reset_index(drop=True)
mask_val     = X_val[features_list].notna().all(axis=1)
X_val_drop   = X_val[features_list][mask_val].reset_index(drop=True)
y_val_drop   = y_val[mask_val].reset_index(drop=True)

model_drop = LinearRegression(fit_intercept=True)
model_drop.fit(X_train_drop, y_train_drop)
y_pred_drop = model_drop.predict(X_val_drop)
results_1a.append(print_metrics('drop_rows', y_val_drop, y_pred_drop,
                                 len(X_train_drop)))

# %%
# Summary table
results_1a_df = pd.DataFrame(results_1a).sort_values('RMSE')
print(results_1a_df[['label','n_train','MAE','RMSE','Mean Error',
                      'Within 20% (%)','No Overestimation (%)']].to_string(index=False))

# Bar chart: RMSE comparison
bar_1a = alt.Chart(results_1a_df).mark_bar().encode(
    x=alt.X('label:N', title='Imputation Strategy',
            axis=alt.Axis(labelAngle=0)),
    y=alt.Y('RMSE:Q', title='Validation RMSE ($)'),
    color=alt.Color('label:N', legend=None),
    tooltip=['label', 'RMSE', 'Within 20% (%)'],
).properties(title='Sub-experiment 1A - RMSE by imputation strategy', width=300, height=250)

bar_1a_w20 = alt.Chart(results_1a_df).mark_bar().encode(
    x=alt.X('label:N', title='Imputation Strategy',
            axis=alt.Axis(labelAngle=0)),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)'),
    color=alt.Color('label:N', legend=None),
    tooltip=['label', 'RMSE', 'Within 20% (%)'],
).properties(title='Sub-experiment 1A - Within 20% by imputation strategy', width=300, height=250)

(bar_1a | bar_1a_w20)

# %% [markdown]
# Pre-experiment shows improved RMSE and business objectives when dropping rows.
#
# ### C.3 Fit Model
#
#

# %%
# Winner of Pre-Experiment is: drop_rows!
winner_1a_label   = 'drop_rows'
X_train_best      = X_train_drop
y_train_best      = y_train_drop
X_val_best        = X_val_drop
y_val_best        = y_val_drop

# Fit model:
results_1b = []

for fit_intercept in [True, False]:
    model = LinearRegression(fit_intercept=fit_intercept)
    model.fit(X_train_best, y_train_best)
    y_pred = model.predict(X_val_best)
    label  = f'fit_intercept={fit_intercept}'
    results_1b.append(print_metrics(label, y_val_best, y_pred,
                                     len(X_train_best)))

# %%

# %% [markdown]
# ---
# ## D. Model Evaluation

# %% [markdown]
# ### D.1 Model Technical Performance

# %%
# Summary table
results_1b_df = pd.DataFrame(results_1b).sort_values('RMSE')
print(results_1b_df[['label','n_train','MAE','RMSE','Mean Error',
                      'Within 20% (%)','No Overestimation (%)']].to_string(index=False))

# Bar chart: RMSE comparison
bar_1b = alt.Chart(results_1b_df).mark_bar().encode(
    x=alt.X('label:N', title='fit_intercept', axis=alt.Axis(labelAngle=0)),
    y=alt.Y('RMSE:Q', title='Validation RMSE ($)'),
    color=alt.Color('label:N', legend=None),
    tooltip=['label', 'RMSE', 'Within 20% (%)'],
).properties(title='Sub-experiment 1B - RMSE by fit_intercept', width=300, height=250)

bar_1b_w20 = alt.Chart(results_1b_df).mark_bar().encode(
    x=alt.X('label:N', title='fit_intercept', axis=alt.Axis(labelAngle=0)),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)'),
    color=alt.Color('label:N', legend=None),
    tooltip=['label', 'RMSE', 'Within 20% (%)'],
).properties(title='Sub-experiment 1B - Within 20% by fit_intercept', width=300, height=250)

(bar_1b | bar_1b_w20)

# %%
# Record the winning model for the evaluation section
model_best = LinearRegression(fit_intercept=True)
model_best.fit(X_train_best, y_train_best)
y_val_pred_best = model_best.predict(X_val_best)

# Full metrics for the winning configuration
rmse_best  = root_mean_squared_error(y_val_best, y_val_pred_best)
mae_best   = mean_absolute_error(y_val_best, y_val_pred_best)
me_best    = mean_error(y_val_best, y_val_pred_best)
w20_best   = within_20pct(y_val_best, y_val_pred_best)
noov_best  = no_overestimation(y_val_best, y_val_pred_best)

print("Best configuration: drop_rows + fit_intercept=True")
print(f"Validation RMSE: {rmse_best:.1f}")
print(f"Validation MAE: {mae_best:.1f}")
print(f"Validation Mean Error: {me_best:.1f}")
print(f"Fulfillment of business objective (within 20%): {w20_best*100:.1f}%")
print(f"Fulfillment of business objective (no overestimation): {noov_best*100:.1f}%")

print("\nTen example predictions vs true values:")
comparison_df = pd.DataFrame({
    'True Values': np.asarray(y_val_best).flatten()[:10],
    'Predicted Values': y_val_pred_best.flatten()[:10],
    'Difference': (np.asarray(y_val_best).flatten()[:10] - y_val_pred_best.flatten()[:10])
})
# Print sorted:
print(comparison_df.sort_values('True Values').to_string(index=False))

# %%
model_performance_explanations = """

Pre-Experiment: Dropping rows with missing values (drop_rows) outperforms 
median imputation (median_impute) on RMSE and business objectives and was used as 
the training data for the main experiment.

The main experiment shows that fit_intercept=True does not
produce better RMSE, but produces better business objectives.

RMSE is 2% worse, but fulfillment of business objectives of within 20% is 4% better, and no
overstimation is 14% better than fit_intercept=False. This suggests that we have data points in
our dataset which distort linear relationships and cause larger mean squared errors.

The fundamental limiting factor is the train/validation distribution mismatch: training
data is skewed toward older, cheaper vehicles while the validation set contains more
expensive ones that linear regression cannot extrapolate to.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown]
# ### D.2 Business Impact from Current Model Performance
#

# %%
# Scatter plot: predicted vs actual price (sample 500 points for readability)
random.seed(42)
y_val_arr  = np.asarray(y_val_best).flatten()
y_pred_arr = np.asarray(y_val_pred_best).flatten()
idx = random.sample(range(len(y_val_arr)), min(500, len(y_val_arr)))

actual    = y_val_arr[idx]
predicted = y_pred_arr[idx]

# Clamp actual price to 125% of max predicted price for readability
price_cap    = predicted.max() * 1.25
mask         = actual <= price_cap
actual_c     = actual[mask]
predicted_c  = predicted[mask]

# Classify each point by business objective
def classify(act, pred):
    rel_err = (pred - act) / act
    if abs(rel_err) <= 0.20:
        return 'Within ±20% (good)'
    elif rel_err > 0:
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
    title=f'Best run: drop_rows + fit_intercept=True — business outcome (validation, n={len(scatter_df)})',
    width=600, height=600,
)

line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                  scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q'
)
(scatter + ref_line)

# %%
business_impacts_explanations = """
The scatter plot shows that the model tracks the general price trend (green +/- 20%)
but shows overstimations (red) particular the in lower price ranges
and underestimations (orange) throughout the price range.

For the business objective (re-sale pricing within +/-20%), 
the model is not yet reliable enough as a standalone tool.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown]
# ## E. Conclusion

# %%
experiment_outcome = "Hypothesis Partially Confirmed"

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %%
experiment_results_explanations = """
In the first experiment, my hunch wasn't confirmed that dropping would
reduce performance because engine capacity and fuel consumption 
aren't important factors. Rather just taking the median led to worse results.

The main experiment is more nuanced: fit_intercept=True does not produce 
better RMSE, but produces better business objectives.

Best configuration: drop_rows + fit_intercept=True.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

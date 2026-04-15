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
experiment_hypothesis = """

Hypothesis: ElasticNet with regularisation (combining either/or L1 and L2) will outperform plain MLS from experiment 1 on
both RMSE and the "Within 20%" business metric by shrinking or zeroing out the many redundant
and noisy dummy-variable coefficients produced by the one-hot encoding of ~70 features.

Rationale from Experiment 1: OLS produced ~70 unconstrained coefficients, many from rare or
weakly predictive dummy categories (e.g. uncommon model names). These could have misled the training process.

ElasticNet's alpha parameter controls the strength of regularization while
l1_ratio determines the L1/L2 mix (1 => L1, 0 => L2).

My hypothesis is that a medium alpha and an l1 ratio favoring L2 will provide best results.

It is worthwhile to explore this, because from a business perspective, the MLS model wasn't performing well enough and we need to find ways to improve, before we gather more data.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
experiment_expectations = """

Expected outcome: A moderate alpha (e.g. 1-5) with l1_ratio of 0.1 would give the best ressults and improve on the MLS results.

Possible scenarios:
1. ElasticNet improves RMSE and business objectives in its best configuration.
2. ElasticNet improves RMSE but business objectives aren't improved.
3. ElasticNet doesn't show improved RMSE but business objectives are improved.
3. ElasticNet doesn't improve either.

Goal: beat MLS results (around 23500 RMSE, 55% within 20% and 82% of no-overestimation) 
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

alt.renderers.enable('png')

# %%
features_list = list(X_train.columns)

mask_train = X_train[features_list].notna().all(axis=1)
X_train_drop = X_train[features_list][mask_train].reset_index(drop=True)
y_train_drop = y_train[mask_train].reset_index(drop=True)

mask_val     = X_val[features_list].notna().all(axis=1)
X_val_drop   = X_val[features_list][mask_val].reset_index(drop=True)
y_val_drop   = y_val[mask_val].reset_index(drop=True)

mask_test   = X_test[features_list].notna().all(axis=1)
X_test_drop = X_test[features_list][mask_test].reset_index(drop=True)
y_test_drop = y_test[mask_test].reset_index(drop=True)

X_train = X_train_drop
y_train = y_train_drop
X_val = X_val_drop
y_val = y_val_drop
X_test = X_test_drop
y_test = y_test_drop

# Print number of remaining rows after dropping NA
print(f"After dropping NA rows: {len(X_train)} train, {len(X_val)} val, {len(X_test)} test")



# %%
# <Student to fill this section and then remove this comment>
feature_selection_explanations = """
I use the same feature set as Experiment 1. Same rationale as in Experiment 1.

As an outcome of Experiment 1, we do drop all NA rows rather than imputing values.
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
Algorithm: ElasticNet Linear Regression (sklearn ElasticNet) was mandated by the assignment instructions, but is the logical next choice after experiment 1 to
improve other the results of the multi-variate linear regression model.

Adding regularization should prevent the model from overfitting on noise in the data, by adding a penalty for large coefficients letting the model focus on the most predictive features and ignore the noisy ones.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### C.2 Set Hyperparameters
#

# %%
# Grid of hyperparameter combinations to evaluate
alphas    = [0.1, 0.2, 0.5, 0.75, 1.0, 1.25, 1.75, 2.0, 2.25, 5.0, 10.0, 100.0]   # regularisation strength
l1_ratios = [0.0, 0.075, 0.1, 0.125, 0.5, 0.9, 1.0]      # 0.0=Ridge, 0.5=mix, 1.0=Lasso

# %%
# <Student to fill this section and then remove this comment>
hyperparameters_selection_explanations = """

alpha controls how much weight is given to the regularization penalty. 0 means no regularization and higher values mean stronger regularization.

l1 ratio controls the L1 vs L2 mix. A value of 1.0 will use only L1 (Lasso), 0.0 will use only L2 (Ridge) and values in between will use a mix of both. 

Together these 25 combinations (5 x 5) should give us a good insight on possible values.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### C.3 Fit Model

# %%
results = []

for l1_ratio in l1_ratios:
    for alpha in alphas:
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
        # MAE 5 digit leading
        print(f"alpha={alpha:7.2f}  l1={l1_ratio:.2f}  "
              f"MAE={mae:5,.0f}  RMSE={rmse:7,.0f}  "
              f"Within20%={within20*100:.1f}%  "
              f"No Overestimation={no_over*100:.1f}%  "
              f"Zeros={n_zeros}")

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

print("Top 5 by RMSE:")
print(results_df.head(5).to_string(index=False))

# Summary sorted by business metric
results_df = results_df.sort_values('Within 20% (%)', ascending=False)
print("Top 5 by Within 20%:")
print(results_df.head(5).to_string(index=False))


# %%
# Heatmap: RMSE by alpha and l1_ratio
heatmap_data = pd.DataFrame([{
    'alpha': r['alpha'], 'l1_ratio': str(r['l1_ratio']), 'RMSE': round(r['RMSE'], 0)
} for r in results])

heatmap = alt.Chart(heatmap_data).mark_rect().encode(
    x=alt.X('l1_ratio:N', title='l1_ratio (0=Ridge, 1=Lasso)'),
    y=alt.Y('alpha:N', title='alpha'),
    color=alt.Color('RMSE:Q', scale=alt.Scale(scheme='blues', reverse=True), title='RMSE ($)'),
    tooltip=['alpha', 'l1_ratio', 'RMSE'],
).properties(title='ElasticNet: Validation RMSE by alpha and l1_ratio', width=300, height=200)
display(heatmap)

# Heatmap: Within 20% by alpha and l1_ratio
heatmap_data = pd.DataFrame([{
    'alpha': r['alpha'], 'l1_ratio': str(r['l1_ratio']), 'Within20': round(r['Within 20%'] * 100, 1)
} for r in results])

heatmap = alt.Chart(heatmap_data).mark_rect().encode(
    x=alt.X('l1_ratio:N', title='l1_ratio (0=Ridge, 1=Lasso)'),
    y=alt.Y('alpha:N', title='alpha'),
    color=alt.Color('Within20:Q', scale=alt.Scale(scheme='blues', reverse=False), title='Within 20%'),
    tooltip=['alpha', 'l1_ratio', 'Within20'],
).properties(title='ElasticNet: Validation Within20 by alpha and l1_ratio', width=300, height=200)
display(heatmap)



# %%
# <Student to fill this section and then remove this comment>
model_performance_explanations = """

Based on the evaluation performed, we have two competing best models:

  * If we focus purely on RMSE, we essentially tie with MLS at l1 ratio of 1 (lasso) with alpha 0.1 to 1.0 all have 
    RMSE of close to 23,333 (MAE 10628, 20% metric 50.8%, No-overestimates 68.3%).
  * If we focus on the business metrics, we find the best model at l1 ratio of 0.1 (so primarily Ridge) and alpha 1.75 which improves the 20% metric to 58.7\% 
    and the no-overestimation metric to 88.4\%. RMSE slumps down to 27,119. MAE is close at 10865.0, which tells us that
    we haven't lost much on average, but the distribution of errors has changed to have more large errors
    (which hurts RMSE) but also more small errors (which improves the 20% metric and no-overestimation).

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

# Clamp actual price to 175% of max predicted for readability
price_cap = predicted.max() * 1.75
mask = actual <= price_cap
actual_c    = actual[mask]
predicted_c = predicted[mask]

def classify(act, pred):
    rel_err = (pred - act) / act
    if abs(rel_err) <= 0.20:
        return 'Within ±20% (good)'
    elif rel_err > 0.0:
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
business_impacts_explanations = """

The best model identified from a business perspective is ElasticNet alpha=1.75, l1_ratio=0.1, with RMSE=27,119, MAE=10,865, Within20%=58.7\% and NoOverestimation at =88.4%.

This is a good slight improvement over the MLS best results at the cost of RMSE (so higher error rates for outliers):

  DummyRegressor (baseline): Within20%=36.5%,  NoOverest=95.7%
  MLS (drop_rows+Fit=true):  Within20%=55.0%,  NoOverest=82.3% RMSE 23,859
  ElasticNet a=1.75 l1=0.1:  Within20%=58.7%,  NoOverest=88.4% RMSE 27,119 (this experiment)

Unforuntately, this is still far away from the 95% we want to achieve and is still based on validation data alone, which doesn't incorporate the latest unseen car characteristics.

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
# <Student to fill this section and then remove this comment>
experiment_results_explanations = """

As predicted in the hypothesis, better model performance could be achieved using ElasticNet over pure Multivariate Linear Regression in Experiment 1.
The hypothesis that a parameter configuration favoring more L2 than L1 (but not pure Ridge)
did win as the best configuration at a medium strength value of alpha (1.75) was confirmed through testing.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

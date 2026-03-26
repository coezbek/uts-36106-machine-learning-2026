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
# <Student to fill this section and then remove this comment>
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
experiment_id = "3"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %%
experiment_hypothesis = """
Hypothesis: KNN regression will perform worse than ElasticNet for this dataset because its
predictions are bounded by the price range of similar cars seen during training.

In Experiments 1 and 2 we found the validation set contains newer and more expensive vehicles
than the training set. A linear model at least extrapolates via learned coefficients -- it
can predict prices above the training maximum if the feature values point that way. KNN
cannot do this. It strictly returns a weighted average of the k nearest training examples,
so if an expensive validation car (say a 2024 luxury SUV) has no close neighbours in the
training data, KNN will pull the prediction toward whatever cheaper cars happen to be nearby.
The newer the model or the rarer the brand, the worse this gets.

This makes KNN a useful test of whether local similarity is helpful or harmful given the
train/val distribution gap we already identified.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
experiment_expectations = """
Expected outcome: KNN will do reasonably well on mid-range cars where training data is dense,
but will underestimate expensive and newer vehicles, producing a lower Within 20% than the
Ridge model from Experiment 2 (57.4%).

Possible outcomes:
1. KNN performs worse than Ridge (expected): distribution mismatch means expensive validation
   cars have no close neighbours, so the prediction gets pulled toward cheaper training cars.
   The more unique a model or brand in the validation set, the bigger the error.
2. KNN performs similarly to Ridge: the one-hot encoded feature space happens to place
   expensive validation cars close enough to expensive training cars that averaging works.
3. Small k overfits to individual noisy prices while large k converges to a regional average.
   Neither extreme is likely to beat ElasticNet.

The main question is whether distance weighting helps at all, or whether the nearest
neighbours for out-of-distribution cars are simply too dissimilar to give useful prices.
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
feature_selection_explanations = """
Same feature set as Experiments 1 and 2. Keeping the features identical allows a direct
comparison of model class performance without confounding from feature differences.

One thing to note for KNN specifically: distance calculations are sensitive to feature scale.
The StandardScaler in the pipeline is essential here -- without it, age_at_sale would dominate
the distance metric simply because its range is much larger than the binary dummy columns.
With scaling, brand, model, fuel type and age all contribute roughly equally to how similar
two cars are considered to be.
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
from sklearn.neighbors import KNeighborsRegressor
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

random.seed(42)
np.random.seed(42)

# %%
algorithm_selection_explanations = """
Algorithm: K-Nearest Neighbours Regression (KNeighborsRegressor).

KNN predicts the price of a car by finding the k most similar cars in the training set
(by Euclidean distance in scaled feature space) and averaging their prices, optionally
weighting closer neighbours more heavily.

It is a natural algorithm to try after linear models because it makes no assumptions about
the shape of the relationship between features and price. A linear model fits one global
function; KNN adapts locally -- in theory, a 2024 Mercedes should be priced based on other
recent Mercedes listings, not averaged over the whole dataset.

However, as noted in the hypothesis, this local behaviour is only useful if similar training
examples actually exist nearby. If they don't, KNN is stuck averaging whatever happens to
be the least-dissimilar cars in the training set.

The pipeline reuses the same imputer and scaler as Experiment 2, so any difference in
results is attributable to the model, not the preprocessing.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown]
# ### C.2 Set Hyperparameters
#

# %%
# Hyperparameter grid
n_neighbors_list = [3, 5, 10, 20, 50]
weights_list     = ['uniform', 'distance']

# %%
hyperparameters_selection_explanations = """
n_neighbors (3, 5, 10, 20, 50): controls how many training cars are used for each prediction.
A small k gives very local, high-variance predictions -- sensitive to individual noisy prices.
A large k averages over many cars and loses the local structure we are hoping KNN provides.
The range from 3 to 50 should cover both extremes and help identify the sweet spot.

weights ('uniform', 'distance'): uniform gives all k neighbours equal weight; distance weights
each neighbour inversely by how far away it is. If the nearest neighbour is a very similar
car, distance weighting should amplify that signal. If the nearest neighbours are all quite
dissimilar (which is the problem we expect for expensive cars), it probably won't help much.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### C.3 Fit Model

# %%
results = []

for n_neighbors in n_neighbors_list:
    for weights in weights_list:
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler',  StandardScaler()),
            ('model',   KNeighborsRegressor(n_neighbors=n_neighbors, weights=weights)),
        ])
        pipeline.fit(X_train[features_list], np.asarray(y_train).flatten())
        y_val_pred = pipeline.predict(X_val[features_list])

        y_val_arr = np.asarray(y_val).flatten()
        mae      = mean_absolute_error(y_val_arr, y_val_pred)
        rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
        mean_err = float(np.mean(y_val_pred - y_val_arr))
        within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
        no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))

        results.append({
            'n_neighbors': n_neighbors, 'weights': weights,
            'pipeline': pipeline,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
        })
        print(f"k={n_neighbors:2d}  weights={weights:8s}  "
              f"MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
              f"Within20%={within20*100:.1f}%  NoOverest={no_over*100:.1f}%")

# %% [markdown]
# ---
# ## D. Model Evaluation

# %% [markdown]
# ### D.1 Model Technical Performance

# %%
# Summary table sorted by Within 20% (business metric)
results_df = pd.DataFrame([{
    'n_neighbors': r['n_neighbors'], 'weights': r['weights'],
    'MAE': round(r['MAE'], 0), 'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in results]).sort_values('Within 20% (%)', ascending=False)
print(results_df.to_string(index=False))

# Line chart: Within 20% vs n_neighbors for each weight strategy
chart_data = pd.DataFrame([{
    'n_neighbors': r['n_neighbors'],
    'weights': r['weights'],
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'RMSE': round(r['RMSE'], 0),
} for r in results])

line_chart = alt.Chart(chart_data).mark_line(point=True).encode(
    x=alt.X('n_neighbors:O', title='n_neighbors'),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)', scale=alt.Scale(zero=False)),
    color=alt.Color('weights:N', title='weights'),
    tooltip=['n_neighbors', 'weights', 'Within 20% (%)', 'RMSE'],
).properties(
    title='KNN: Within 20% by n_neighbors and weights (validation)',
    width=400, height=300,
)
line_chart

# %%
model_performance_explanations = """
Results (validation set, 10 combinations):

  k= 3  distance:  MAE=11,879  RMSE=25,014  MeanErr=-9,428   Within20%=52.5%  NoOverest=96.3%
  k= 3  uniform:   MAE=12,027  RMSE=25,306  MeanErr=-9,608   Within20%=50.6%  NoOverest=96.3%
  k= 5  distance:  MAE=12,085  RMSE=25,234  MeanErr=-9,891   Within20%=50.2%  NoOverest=96.3%
  k= 5  uniform:   MAE=12,255  RMSE=25,517  MeanErr=-10,091  Within20%=49.3%  NoOverest=96.4%
  k=10  distance:  MAE=12,378  RMSE=25,331  MeanErr=-10,667  Within20%=46.8%  NoOverest=97.0%
  k=10  uniform:   MAE=12,604  RMSE=25,572  MeanErr=-10,901  Within20%=45.8%  NoOverest=97.0%
  k=20  distance:  MAE=12,885  RMSE=26,286  MeanErr=-11,213  Within20%=42.0%  NoOverest=96.8%
  k=20  uniform:   MAE=13,154  RMSE=26,615  MeanErr=-11,432  Within20%=40.6%  NoOverest=96.7%
  k=50  distance:  MAE=13,955  RMSE=27,616  MeanErr=-12,331  Within20%=34.7%  NoOverest=96.5%
  k=50  uniform:   MAE=14,303  RMSE=27,960  MeanErr=-12,498  Within20%=32.2%  NoOverest=96.0%

Two clear patterns. First, performance degrades monotonically as k increases. The single
nearest neighbour contains more useful information than averaging across a wider neighbourhood,
which is the opposite of what usually helps for noisy data. This suggests the feature space
is actually quite discriminative -- two cars with the same brand, model year and body type
are genuinely similar in price.

Second, distance weighting consistently beats uniform at every k, though the gap is small
(around 1-2 pp Within 20%). This is expected: the closest neighbour should matter more.

The No Overestimation rate is striking -- it is ~96-97% across all settings. KNN almost
never overestimates. The flip side is a large systematic underestimation (mean error around
-9,000 to -12,500 depending on k). KNN is essentially bounded by training prices and cannot
predict anything above the training price ceiling.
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

print(f"Best (Within 20%): k={best['n_neighbors']}, weights={best['weights']}")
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
    title=f'Best KNN (k={best["n_neighbors"]}, weights={best["weights"]}) — business outcome (validation, n={len(scatter_df)})',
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
Best model (k=3, distance): Within 20% = 52.5%, No Overestimation = 96.3%, RMSE = 25,014

Compared to prior models:
  Baseline (DummyRegressor): Within20%=36.5%,  NoOverest=95.7%
  OLS Exp.1 (drop_rows):     Within20%=31.2%,  NoOverest=68.0%
  Ridge Exp.2 (alpha=1):     Within20%=57.4%,  NoOverest=84.9%
  KNN Exp.3 (k=3, distance): Within20%=52.5%,  NoOverest=96.3%  <- this experiment

KNN is the safest model we have built so far -- a 96.3% No Overestimation rate means we
almost never overestimate a car's resale value, which is the failure mode that most directly
hurts RentACar's balance sheet. For a rental company trying to avoid writing down assets, that
is valuable.

However, the Within 20% rate of 52.5% is worse than Ridge, meaning fewer overall valuations
are accurate enough to be useful. The massive negative mean error (-9,428) means we would on
average price cars roughly $9k below market, leaving significant money on the table.

The trade-off in practice: KNN gives conservative, safe estimates but would consistently
undervalue the fleet. Ridge gives more accurate estimates on average but occasionally
overestimates, which is riskier from an accounting perspective.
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
The hypothesis was confirmed: KNN did not beat ElasticNet Ridge on the business metric.

The key insight is the monotonic decay -- Within 20% drops steadily from 52.5% at k=3 all
the way to 32.2% at k=50. This tells us that a car's single nearest neighbour is more
useful than a broad neighbourhood average, which makes sense given the feature space includes
brand and model one-hot columns. Two cars of the same make, model year and body type are
genuinely similar. But as k grows, we pull in increasingly dissimilar cars and their prices
dilute the prediction.

The No Overestimation rate of ~96% is the clearest sign of the extrapolation problem. KNN
predictions are anchored to training prices. When the validation set contains newer, more
expensive vehicles than anything in training, KNN has no way to predict above the training
ceiling -- it just returns a weighted average of the nearest (still cheaper) training cars.
A Ridge model at least extrapolates via its coefficients.

Whether to prefer Ridge or KNN depends on the business priority. Ridge is more accurate
overall (57.4% Within 20%) but sometimes overestimates. KNN is safer (96% no overestimation)
but consistently underprices, especially for high-value vehicles.

For future experiments, tree-based methods (e.g. Random Forest or Gradient Boosting) are
the most promising next step. They handle high-dimensional mixed feature spaces better than
KNN, can capture non-linear interactions between age/brand/model without the extrapolation
ceiling, and are generally more robust to the kind of distribution shift we see here.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

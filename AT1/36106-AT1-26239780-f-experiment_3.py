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
than the training set. A linear model at least extrapolates via learned coefficients - it
can predict prices above the training maximum if the feature values point that way. 

KNN cannot do this. It strictly returns a weighted average of the k nearest training examples,
so if an expensive validation car (say a 2024 luxury SUV) has no close neighbours in the
training data, KNN will pull the prediction toward whatever cheaper cars happen to be nearby.
The newer the model or the rarer the brand, the worse this gets.

On the other hand it could be that the local similarity to other features helps us 
with our no overestimation objective, even if it hurts the within 20% objective.


"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %%
experiment_expectations = """
We hypothesize that RMSE and 20% objective will be worse, but overestimation objective will be improved over ElasticNet from experiment 2.

"""
alt.renderers.enable('png')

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
feature_selection_explanations = """
I use the same feature set as Experiment 1 and 2. Same rationale as in Experiment 1.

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
(by Euclidean distance) and averaging their prices, optionally
weighting closer neighbours more heavily.

It is a natural algorithm to try after linear models because its general applicability to the same class of problems.

However, as noted in the hypothesis, this local behaviour is only useful if similar training
examples actually exist nearby. If they don't, KNN can get stuck averaging whatever happens to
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
n_neighbors_list = [3, 5, 10, 50]
p_list           = [1.0, 1.5, 2.0, 5.0, 10.0, 20.0]

# %%
hyperparameters_selection_explanations = """
n_neighbors (3, 5, 10, 50): controls how many training cars are used for each prediction.
A small k gives very local, high-variance predictions -- sensitive to individual noisy prices.
A large k averages over many cars and loses the local structure we are hoping KNN provides.
The range from 3 to 50 should cover both extremes and help identify the sweet spot.

p (1.0, 1.5, 2.0, 5.0, 10.0, 20.0): the power parameter for the Minkowski distance metric used to find nearest neighbours. p == 1 is equivalent to using manhattan_distance (l1), 
and p == 2 is equivalent to using euclidean_distance (l2).
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown]
# ### C.3 Fit Model

# %%
results = []

for n_neighbors in n_neighbors_list:
    for p in p_list:
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler',  StandardScaler()),
            ('model',   KNeighborsRegressor(n_neighbors=n_neighbors, p=p)),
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
            'n_neighbors': n_neighbors, 'p': p,
            'pipeline': pipeline,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
        })
        print(f"k={n_neighbors:2d}  p={p:>5.1f}  "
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
    'n_neighbors': r['n_neighbors'], 'p': r['p'],
    'MAE': round(r['MAE'], 0), 'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in results]).sort_values('Within 20% (%)', ascending=False)
print(results_df.to_string(index=False))

# Line chart: Within 20% vs n_neighbors for each weight strategy
chart_data = pd.DataFrame([{
    'n_neighbors': r['n_neighbors'],
    'p': r['p'],
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'RMSE': round(r['RMSE'], 0),
} for r in results])

line_chart = alt.Chart(chart_data).mark_line(point=True).encode(
    x=alt.X('n_neighbors:O', title='n_neighbors'),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)', scale=alt.Scale(zero=False)),
    color=alt.Color('p:N', title='p'),
    tooltip=['n_neighbors', 'p', 'Within 20% (%)', 'RMSE'],
).properties(
    title='KNN: Within 20% by n_neighbors and p (validation)',
    width=400, height=300,
)
line_chart

# %%
model_performance_explanations = """

The kNN model shows particularly strong performance on small clusters (k==3) with medium distance metrics (p==5.0).

RMSE and Within20% both have their best values close together and NoOverstimation score is consistently above 95% across all settings, which is very good.

RMSE of 23696 is also a presentable result in comparison to ElasticNet.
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

print(f"Best (Within 20%): k={best['n_neighbors']}, p={best['p']}")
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
    title=f'Best KNN (k={best["n_neighbors"]}, p={best["p"]}) — business outcome (validation, n={len(scatter_df)})',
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
Best model (k=3, p==5): 
Within 20% = 53.2%, No Overestimation = 96.9%, RMSE = 23,696

As visible on the graph, model performance regarding overestimation is excellent and the only model to achieve a passing grade towards our business objective of 95% No Overestimation.

On the hand the few outliers visible on the graph are catastrophic in their overestimation (160.000 AUD predicted vs 80.000 AUD actual), showing the weakness of the KNN model with a low k to guard against outlier cases.

Since overestimation is almost eliminated, but within20% metric and RMSE remain equally high, for the business case this means that the KNN is strongly understimating the value of a large part of test cases.

This would achieve the overestimation objective, but at least on paper reduce profits of the car rental company until actuals are obtained. The business owner thus likely wouldn't like this model performance.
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
The hypothesis was confirmed: KNN did not beat ElasticNet Ridge on the business metric within 20%, but exceeded it on the No Overestimation metric (96% vs 8) and on RMSE.

  DummyRegressor (baseline): Within20%=36.5%,  NoOverest=95.7%
  MLS (drop_rows+Fit=true):  Within20%=55.0%,  NoOverest=82.3% RMSE 23,859
  ElasticNet a=1.75 l1=0.1:  Within20%=58.7%,  NoOverest=88.4% RMSE 27,119
  knn k=3 p=5.0:             Within20%=53.2%,  NoOverest=96.9%,RMSE 23,696 (this experiment)

This leaves us in a tough spot to select the 'winner' as best model at this point. Is is clear that all models failed to attain the 
desired performance metrics of 95% on both within 20% and no overestimation, 
but KNN is the only one to achieve the 95% threshold on no overestimation, while ElasticNet is the only one to achieve the 95% threshold on within 20%.

As we already know from EDA that the test dataset is even more shifted towards newer, more expensive and less driven cars, we would assume that the kNN model will
perform identically well on the NoOverstimation benchmark but drop even further on the accuracy benchmark, while the Elastic net will degrade less severely, 
but still drop on both benchmarks.
This final test was performed below (even though it is clear that we will not deploy these models based on
insufficient performance).

>>>> see below

Results below show that knn k=3/p=5 catastrophically underperforms the test set (RMSE of > 100,000) of mostly unseen high priced cars with only 10% within 20 and less than 50\% on no-overestimation. Despite our hypothesis,
the outlier cars of our training dataset seem closer to the test dataset cases and pull the predictions in the wrong direction, creating bands of incorrect results.

ElasticNet (a=1.75,l1=0.1) does better than expected, but also degrades severely to RMSE 36,455, 33% within 20\% and 55% no overestimation, 
showing that the test set is indeed very different from the training set and that our models are not able to generalise well to it.


"""

# %%
from sklearn.linear_model import ElasticNet 
X_trainval = X_train                                                                                                                                                                               
y_trainval  = y_train

y_test_arr = np.asarray(y_test).flatten()                                                                                                                                                                                                 
                                                                                                                                                                                                                                          
candidates = [  
    ('ElasticNet (alpha=1.75, l1=0.1)',  Pipeline([
        ('imputer', SimpleImputer(strategy='median')),                                                                                                                                                                                    
        ('scaler',  StandardScaler()),                                                                                                                                                                                                    
        ('model',   ElasticNet(alpha=1.75, l1_ratio=0.1, max_iter=5000)),                                                                                                                                                                  
    ])),                                                                                                                                                                                                                                  
    ('KNN (k=3, p=5)', Pipeline([
        ('imputer', SimpleImputer(strategy='median')),                                                                                                                                                                                    
        ('scaler',  StandardScaler()),
        ('model',   KNeighborsRegressor(n_neighbors=3, p=5)),
    ])),                                                                                                                                                                                                                                  
]
                                                                                                                                                                                                                                          
test_results = []
for label, pipe in candidates:
    pipe.fit(X_trainval[features_list], np.asarray(y_trainval).flatten())
    y_pred = pipe.predict(X_test[features_list])                                                                                                                                                                                          
    mae      = mean_absolute_error(y_test_arr, y_pred)                                                                                                                                                                                    
    rmse     = root_mean_squared_error(y_test_arr, y_pred)                                                                                                                                                                                
    mean_err = float(np.mean(y_pred - y_test_arr))                                                                                                                                                                                        
    within20 = float(np.mean(np.abs(y_pred - y_test_arr) / np.abs(y_test_arr) <= 0.20))                                                                                                                                                   
    no_over  = float(np.mean(y_test_arr >= y_pred * 0.8))                                                                                                                                                                                 
    test_results.append({                                                                                                                                                                                                                 
        'model': label, 'pipeline': pipe, 'y_pred': y_pred,                                                                                                                                                                               
        'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,                                                                                                                                                                                 
        'Within 20%': within20, 'No Overestimation': no_over,
    })                                                                                                                                                                                                                                    
    print(f"{label}  |  MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
          f"MeanErr={mean_err:+,.0f}  Within20%={within20*100:.1f}%  NoOverest={no_over*100:.1f}%")                                                                                                                                       
                                                                                                                                                                                                                                          
# Summary table                                                                                                                                                                                                                           
summary_df = pd.DataFrame([{                                                                                                                                                                                                              
    'Model': r['model'],                                                                                                                                                                                                                  
    'MAE': round(r['MAE'], 0),
    'RMSE': round(r['RMSE'], 0),                                                                                                                                                                                                          
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),                                                                                                                                                                                    
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in test_results])                                                                                                                                                                                                                 
print()         
print(summary_df.to_string(index=False))                                                                                                                                                                                                  
                                                                                                                                                                                                                                          
# Side-by-side scatter: actual vs predicted, business-outcome coloured                                                                                                                                                                    
import random; random.seed(42)                                                                                                                                                                                                            
idx = random.sample(range(len(y_test_arr)), min(500, len(y_test_arr)))                                                                                                                                                                    
                                                                                                                                                                                                                                          
def classify(act, pred):
    rel_err = abs(pred - act) / act                                                                                                                                                                                                       
    if rel_err <= 0.20:         return 'Within +/-20% (good)'                                                                                                                                                                             
    elif act < pred * 0.8:      return 'Overestimated >20% (bad)'                                                                                                                                                                         
    else:                       return 'Underestimated >20% (ok)'                                                                                                                                                                         
                                                                                                                                                                                                                                          
color_scale = alt.Scale(                                                                                                                                                                                                                  
    domain=['Within +/-20% (good)', 'Underestimated >20% (ok)', 'Overestimated >20% (bad)'],
    range=['#2ca02c', '#ff7f0e', '#d62728'],                                                                                                                                                                                              
)                                                                                                                                                                                                                                         
                                                                                                                                                                                                                                          
charts = []                                                                                                                                                                                                                               
for r in test_results:
    actual    = y_test_arr[idx]
    predicted = np.asarray(r['y_pred'])[idx]                                                                                                                                                                                              
    price_cap = predicted.max() * 1.25
    mask = actual <= price_cap                                                                                                                                                                                                            
    df = pd.DataFrame({
        'Actual ($)':    actual[mask],                                                                                                                                                                                                    
        'Predicted ($)': predicted[mask],
        'Outcome': [classify(a, p) for a, p in zip(actual[mask], predicted[mask])],                                                                                                                                                       
    })                                                                                                                                                                                                                                    
    scatter = alt.Chart(df).mark_circle(opacity=0.55, size=40).encode(
        x=alt.X('Actual ($):Q'),                                                                                                                                                                                                          
        y=alt.Y('Predicted ($):Q'),
        color=alt.Color('Outcome:N', scale=color_scale),                                                                                                                                                                                  
        tooltip=['Actual ($)', 'Predicted ($)', 'Outcome'],
    ).properties(title=r['model'], width=380, height=380)                                                                                                                                                                                 
    lo = df['Actual ($)'].min()                                                                                                                                                                                                           
    hi = df['Actual ($)'].max()                                                                                                                                                                                                           
    ref = alt.Chart(pd.DataFrame({'x': [lo, hi], 'y': [lo, hi]})).mark_line(                                                                                                                                                              
        color='black', strokeDash=[4, 4]).encode(x='x:Q', y='y:Q')                                                                                                                                                                        
    charts.append(scatter + ref)
                                                                                                                                                                                                                                          
(charts[0] | charts[1]).properties(title='Test set: ElasticNet vs KNN')   

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

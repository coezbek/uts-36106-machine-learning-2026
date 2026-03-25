# ---
# jupyter:
#   jupytext:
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

# %% [markdown] cell_id="89dc210d4851445b82f97c2e52a5b495" deepnote_block_group="61750e1045304e77baf79d189d7b9842" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Baseline Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Baseline Notebook**
#
#

# %% [markdown] cell_id="58f110f15a5d49d38a8b281e043663e3" deepnote_block_group="7bf9b5cf997a4718aeff0ed78843aa36" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="7e4c0d99185844f79b757337ebe8b9da" deepnote_block_group="9c1522eacd884292909285bf38290176" deepnote_cell_type="code" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" id="S8jFaNXqvV5W"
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

# %% [markdown] cell_id="8c720ec265a744129d242116413e476b" deepnote_block_group="9e7d73770f5141859f3ed46f04df678b" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information" id="Bv9hJ8IO8MTh"
# ---
# ## Student Information

# %% cell_id="8e78b093a84e48ddb5f8c26af5b8d646" deepnote_block_group="623cf03973814e37809a8125a7247717" deepnote_cell_type="code" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" id="ot2igNok8NbA"
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="db9a21d16c7c44e4bf2aee2741a4c0f7" deepnote_block_group="34557efb15314f3cbd3184aa6d334b76" deepnote_cell_type="code" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" id="NE3R8WY98N_A"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="d1bc7f5d84c74ceb9d5574f19f0c051c" deepnote_block_group="a6278c4267c145588abee20a5e0d6a13" deepnote_cell_type="code" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" id="anavsHjV8OM5"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="c15761b5c17f4296b75fae89f7b6fb6e" deepnote_block_group="754987c371494a059abe690fc1714411" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="Is0ghwXODHkR"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="ae191204b0cd40b5a179bc4e4ff65b3d" deepnote_block_group="b96edfcfcd1b43c99127320fb7ba2ccf" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="6a8ca6a2535448e5a85bbb2d0e606369" deepnote_block_group="5e38c35e37ae434d959b85fd77023c3e" deepnote_cell_type="code" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" id="D79tb2V-lVpJ"
# <Student to fill this section and then remove this comment>
import numpy as np

# %% [markdown] cell_id="5193292092c645e5beb942f43b84cd23" deepnote_block_group="efbc5846eb7e45a68c1485be4bc58dc3" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="04f2a14e580f4bc8afdefe59743374e6" deepnote_block_group="903ec5cad56243eaa5b44e60d5489e7c" deepnote_cell_type="code" deepnote_sorting_key="11" deepnote_source="# <Student to fill this section and then remove this comment>\nimport pandas as pd\nimport altair as alt" id="GBEAwdncnlAx"
# <Student to fill this section and then remove this comment>
import pandas as pd
import altair as alt

# %% [markdown] cell_id="e42b62402338439bb4236e3a11e32806" deepnote_block_group="88be1ba1f70447d9b6a50f3eac92bbde" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Assess Baseline Model" id="N8MNBrC4Zgz6"
# ---
# ## A. Assess Baseline Model

# %% cell_id="a38ed9a3b6f64f979b4dd611e9e645e0" deepnote_block_group="d3cfded31bbe4ac8bfa71b630ec7bb43" deepnote_cell_type="code" deepnote_sorting_key="13" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load data\ntry:\n  X_train = pd.read_csv(at.folder_path / 'X_train.csv')\n  y_train = pd.read_csv(at.folder_path / 'y_train.csv')\n\n  X_val = pd.read_csv(at.folder_path / 'X_val.csv')\n  y_val = pd.read_csv(at.folder_path / 'y_val.csv')\n\n  X_test = pd.read_csv(at.folder_path / 'X_test.csv')\n  y_test = pd.read_csv(at.folder_path / 'y_test.csv')\nexcept Exception as e:\n  print(e)" id="OFdr7RAY4x9x"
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

# %% [markdown] cell_id="758d761101a84e0bb40b0ac6fac50393" deepnote_block_group="b2384e77323442f0acc03447c19bea5d" deepnote_cell_type="markdown" deepnote_sorting_key="14" deepnote_source="### A.1 Generate Predictions with Baseline Model" id="4_tQitOfeDXr"
# ### A.1 Generate Predictions with Baseline Model

# %% cell_id="702c27fecf5e4827964c3e0ac1d6efef" deepnote_block_group="39eec09085eb4ef6af564a3317da4f9a" deepnote_cell_type="code" deepnote_sorting_key="15" deepnote_source="# <Student to fill this section and then remove this comment>" id="Mh6epkAThez5"
# import DummyRegressor for baseline model
from sklearn.dummy import DummyRegressor

model = DummyRegressor(strategy="mean")
model.fit(X_train, y_train)




# %% [markdown] cell_id="01c2a722342a4b6bb5c53896218bf9a3" deepnote_block_group="de4f54314f11479788d5a3a90b01a5eb" deepnote_cell_type="markdown" deepnote_sorting_key="16" deepnote_source="### A.2 Selection of Performance Metrics\n\n> Provide some explanations on why you believe the performance metrics you chose is appropriate\n" id="n5ApYC8BeLsB"
# ### A.2 Selection of Performance Metrics
#

# %% cell_id="3d8d933a3b814eebba52cfe5f9bbdd2a" deepnote_block_group="b1313012e70a482dac9afd280e3385e4" deepnote_cell_type="code" deepnote_sorting_key="17" deepnote_source="# <Student to fill this section and then remove this comment>" id="7We16YIYhez5"
# <Student to fill this section and then remove this comment>
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

def mean_error(y_true, y_pred):
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    return np.mean(y_pred - y_true)

# To model our business objective, let's build a custom scorer
def within_20pct(y_true, y_pred):
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    relative_error = np.abs(y_pred - y_true) / np.abs(y_true)
    return np.mean(relative_error <= 0.20)

# Determine how many of all predictions have overestimated the price of the car so that 
# we earn more than 20% less than what we expected.
def no_overestimation(y_true, y_pred):
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    return np.mean(y_true >= y_pred * 0.8)



# %% cell_id="35f2af279f234661baec3a86772f4591" deepnote_block_group="c4a381f2f4264ea4b4cafe074e0b659f" deepnote_cell_type="code" deepnote_sorting_key="18" deepnote_source="# <Student to fill this section and then remove this comment>\nperformance_metrics_explanations = \"\"\"\nProvide some explanations on why you believe the performance metrics you chose is appropriate\n\"\"\"" id="BiBsv8S_QyD-"
# <Student to fill this section and then remove this comment>
performance_metrics_explanations = """

Mean absolute error (MAE) describes the average deviation from prediction to true values. While not perfect, it is a intuitive metric which has the same unit as the target variable and is easy to conceptually understand.

We, also add RMSE (root mean squared error) to ensure that our evaluation doesn't have issues with catastrophic outliers.

We, also add mean error, because for our business objective it is relevant that we aren't overestimate prices.

We, also explicitly want to track the fulfillment of our business objective, by defining two custom metrics - within_20pct and no_underestimation - both of which range from 0% to 100%, where 0% indicates complete failure to accomplish
business objectives and 100% indicates that all predictions meet the boundary conditions of the business objective. The business metrics could be made more complex to also capture better performance inside the acceptance criteria, but
this is a good starting point.
"""

# %% cell_id="02d1962a6b104d2182eb7dc821ac2da5" deepnote_block_group="a0cebc5b2a9d4a9abf924247b7d3d9f5" deepnote_cell_type="code" deepnote_sorting_key="19" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='performance_metrics_explanations', value=performance_metrics_explanations)" id="Ln-xOAkgQyLh"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='performance_metrics_explanations', value=performance_metrics_explanations)

# %% [markdown] cell_id="d80bf5662caa4e9e9e89a278cdd7c76b" deepnote_block_group="6777596c2eba4f6cbba6b7e8e7e12d4d" deepnote_cell_type="markdown" deepnote_sorting_key="20" deepnote_source="### A.3 Baseline Model Performance\n\n> Provide some explanations on model performance\n" id="q43YtqpdeniY"
# ### A.3 Baseline Model Performance
#
# > Provide some explanations on model performance
#

# %% cell_id="5209dbb1ffad4fe6a908d1f30f108894" deepnote_block_group="9126fd71741446f39413de8e6c90fb89" deepnote_cell_type="code" deepnote_sorting_key="21" deepnote_source="# <Student to fill this section and then remove this comment>" id="x1Q3oxoNhez5"
# <Student to fill this section and then remove this comment>

y_val_pred = model.predict(X_val)
mae = mean_absolute_error(y_val, y_val_pred)
mean_err = mean_error(y_val, y_val_pred)
rmse = root_mean_squared_error(y_val, y_val_pred)
within_20pct_score = within_20pct(y_val, y_val_pred)
no_overestimation_score = no_overestimation(y_val, y_val_pred)
print(f"Validation MAE: {mae:.1f}")
print(f"Validation Mean Error: {mean_err:.1f}")
print(f"Validation RMSE: {rmse:.1f}")
print(f"Fulfillment of business objective (within 20%): {within_20pct_score*100:.1f}%")
print(f"Fulfillment of business objective (no overestimation): {no_overestimation_score*100:.1f}%")

# Provide 10 examples of predictions and their corresponding true values in the validation set
comparison_df = pd.DataFrame({
    'True Values': y_val.values.flatten(),
    'Predicted Values': y_val_pred.flatten()
})
print(comparison_df.head(10))



# %% cell_id="d2cc9c88611f46cda77272495b5b7480" deepnote_block_group="02e07d1f3b754d64af184172045209da" deepnote_cell_type="code" deepnote_sorting_key="22" deepnote_source="# <Student to fill this section and then remove this comment>\nbaseline_performance_explanations = \"\"\"\nProvide some explanations on model performance\n\"\"\"" id="b7S2t4bCQ3Y3"
baseline_performance_explanations = """
The baseline model which simply predicts based on the mean value of the training dataset's target variable, performs as expected. It vastly underestimates the true values.

While this shows great performance to prevent overestimation, it is not what we want as a business as indicated by the very bad performance of 36.5% fulfillment of estimating resale price within 20%.
"""

# %% cell_id="82b562aa34cf4d4dbe2cf31d959eb507" deepnote_block_group="34f679f362f0426184f3edba424e6666" deepnote_cell_type="code" deepnote_sorting_key="23" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='baseline_performance_explanations', value=baseline_performance_explanations)" id="Am6ovHycQ3d8"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='baseline_performance_explanations', value=baseline_performance_explanations)

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

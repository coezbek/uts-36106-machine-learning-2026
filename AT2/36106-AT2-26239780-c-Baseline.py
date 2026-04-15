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
#     display_name: Python 3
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
# DO NOT MODIFY THE CODE IN THIS CELL
# !pip install -q utstd

from utstd.folders import *
from utstd.ipyrenders import *

at = AtFolder(
    course_code=36106,
    assignment="AT2",
)
at.run()

import warnings
warnings.simplefilter(action='ignore')

# %% [markdown]
# ---
# ## Student Information

# %%
# <Student to fill this section and then remove this comment>
student_name = ""
student_id = ""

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
# <Student to fill this section and then remove this comment>

# %% [markdown]
# ### 0.b Import Packages

# %%
# <Student to fill this section and then remove this comment>
import pandas as pd
import altair as alt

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

# %% [markdown]
# ### A.1 Generate Predictions with Baseline Model

# %%
# <Student to fill this section and then remove this comment>

# %% [markdown]
# ### A.2 Selection of Performance Metrics
#
# > Provide some explanations on why you believe the performance metrics you chose is appropriate
#

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
performance_metrics_explanations = """
Provide some explanations on why you believe the performance metrics you chose is appropriate
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='performance_metrics_explanations', value=performance_metrics_explanations)

# %% [markdown]
# ### A.3 Baseline Model Performance
#
# > Provide some explanations on model performance
#

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
baseline_performance_explanations = """
Provide some explanations on model performance
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='baseline_performance_explanations', value=baseline_performance_explanations)

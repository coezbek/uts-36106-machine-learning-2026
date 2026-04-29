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
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %% [markdown]
# # **EDA Notebook**
#
#

# %% [markdown]
# ---
# ## 0. Setup Environment

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# !pip install -q utstd

from utstd.folders import *
from utstd.ipyrenders import *

at = AtFolder(
    course_code=36106,
    assignment="AT3",
)
at.run()

import warnings
warnings.simplefilter(action='ignore')

# %% [markdown]
# ---
# ## Student Information

# %%
# <Student to fill this section>
group_name = ""
student_name = ""
student_id = ""

# %%
# Do not modify this code
print_tile(size="h1", key='group_name', value=group_name)

# %%
# Do not modify this code
print_tile(size="h1", key='student_name', value=student_name)

# %%
# Do not modify this code
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown]
# ---
# ## 0. Python Packages

# %% [markdown]
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %%
# <Student to fill this section>

# %% [markdown]
# ### 0.b Import Packages

# %%
# <Student to fill this section>
import pandas as pd
import altair as alt

# %% [markdown]
# ---
# ## B. Data Understanding

# %%
# Do not modify this code
try:
  df = pd.read_csv(at.folder_path / "product_sub_category.csv")
except Exception as e:
  print(e)

# %% [markdown]
# ### B.1 Explore Dataset

# %%
# <Student to fill this section>

# %%

# %%
# <Student to fill this section>
dataset_insights = """
provide a detailed analysis on the dataset, its dimensions, information, issues, ...
"""

# %%
# Do not modify this code
print_tile(size="h3", key='dataset_insights', value=dataset_insights)

# %% [markdown]
# ### B.2 Explore Feature of Interest `\<put feature name here\>`

# %%
# <Student to fill this section>

# %%

# %%
# <Student to fill this section>
feature_1_insights = """
provide a detailed analysis on the selected feature, its distribution, limitations, issues, ...
"""

# %%
# Do not modify this code
print_tile(size="h3", key='feature_1_insights', value=feature_1_insights)

# %% [markdown]
# ### B.3 Explore Feature of Interest `\<put feature name here\>`

# %%
# <Student to fill this section>

# %%

# %%
# <Student to fill this section>
feature_2_insights = """
provide a detailed analysis on the selected feature, its distribution, limitations, issues, ...
"""

# %%
# Do not modify this code
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown]
# ### B.4 Explore Feature of Interest `\<put feature name here\>`

# %%
# <Student to fill this section>

# %%

# %%
# <Student to fill this section>
feature_n_insights = """
provide a detailed analysis on the selected feature, its distribution, limitations, issues, ...
"""

# %%
# Do not modify this code
print_tile(size="h3", key='feature_n_insights', value=feature_n_insights)

# %%

# %%

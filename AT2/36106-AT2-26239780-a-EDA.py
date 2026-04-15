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
# DO NOT MODIFY THE CODE IN THIS CELL
# !python -m pip -q install utstd

from utstd.folders import *
from utstd.ipyrenders import *

at = AtFolder(
    course_code=36106,
    assignment="AT2",
)
# On Google Colab at.run() works, locally it doesn't:
import sys
if 'google.colab' in sys.modules:
    at.run()
else:
    at.folder_path = Path.cwd() / at.folder_dir

import warnings
warnings.simplefilter(action='ignore')

# %% [markdown]
# ---
# ## Student Information
#

# %%
# My student name and ID (for grading purposes)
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
# <Student to fill this section and then remove this comment>

# Used for disease summaries:
# !python -m pip -q install wikipedia 


# %% [markdown]
# ### 0.b Import Packages

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown]
# My additional imports and package setup for the assignment:

# %%
import random
import numpy as np
from IPython.display import display

# Reproducible random number generation:
random.seed(42)
np.random.seed(42)

alt.data_transformers.enable("vegafusion") # Allow large datasets in Altair
alt.renderers.enable('png') # Render output to PNG format

import wikipedia

# %% [markdown]
# ---
# ## A. Project Description
#

# %%
# <Student to fill this section and then remove this comment>
business_objective = """
For this assignment, we will assume the business objective of 
Explain clearly what is the goal of this project for the business. How will the results be used? What will be the impact of accurate or incorrect results?
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_objective', value=business_objective)

# %% [markdown]
# ---
# ## B. Dataset Understanding (Global Interpretation)

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
try:
  df = pd.read_csv(at.folder_path / "disease.csv")
except Exception as e:
  print(e)

# %% [markdown]
# How many rows and columns are in the dataset?

# %%
# Review the shape of the dataset (number of rows and columns):
print(f"Dataset shape:")
print(f"  Rows:    {df.shape[0]:>5}")
print(f"  Columns: {df.shape[1]:>5}")

# %% [markdown]
# How did Pandas interpret the data? Are there any issues with the data types?

# %%
# Use df.info() to get a first overview of the dataset and how Pandas interpreted the data
df.info()

# %% [markdown]
# First 5 rows of the dataset:

# %%
# Print the 5 first rows of the dataset to get a quick overview of the data:
df.head(5)

# %% [markdown]
# Review all columns and their data types:

# %%
# Use my own function to get summary statistics for all columns, including categorical ones
# df.describe(include="all").T # Transpose for better readability

for col in df.columns:
  na_values = df[col].isna().sum()
  
  if df[col].dtype == "object":
    unique_values = df[col].dropna().unique()

    # Print unique value counts for categorical columns, but only if there are not too many unique values to avoid overwhelming output:
    if len(unique_values) <= 20:
      value_counts = df[col].value_counts(dropna=False)
      print(f"{f"'{col}'":>25} is {f"categorical":>12} with {len(unique_values)} unique values: {", ".join([f"{k}: {v}" for k, v in value_counts.to_dict().items()])}")
    else:
      # Print top 10 most common values for columns with many unique values:
      value_counts = df[col].value_counts(dropna=False).sort_values(ascending=False).head(10)
      print(f"{f"'{col}'":>25} is {f"categorical":>12} with {len(unique_values)} unique values. Top 10 most common values: {", ".join([f"{k}: {v}" for k, v in value_counts.to_dict().items()])}")

  elif df[col].dtype in ["int64", "float64"]:
    print(f"{f"'{col}'":>25} is {f"numerical":>12} with range {df[col].min():.1f} to {df[col].max():.1f} - Avg: {df[col].mean():.2f}, Std: {df[col].std():.2f}, Median: {df[col].median():.2f}, 25% Quartile: {df[col].quantile(0.25):.2f}, 75% Quartile: {df[col].quantile(0.75):.2f}")



# %%
# Personal columns likely have no predictive value and may raise ethical and privacy concerns. They should be excluded from analysis.
personal_info_columns = [
    "customer_id",
    "patient_id",
    "full_name",
    "address",
    "address_number",
    "street_name",
    "street_suffix",
    "postcode",
    "city",
    "state",
    "email",
    "phone",
]

symptom_columns = [
    "has_night_blindness",
    "has_fatigue",
    "has_bleeding_gums",
    "has_bone_pain",
    "has_muscle_weakness",
    "Peripheral neuropathy",
    "has_memory_problems",
    "has_pale_skin",
    "symptoms_count",
]

numeric_feature_candidates = [
    "age",
    "bmi",
    "vitamin_a_intake",
    "vitamin_c_intake",
    "vitamin_d_intake",
    "vitamin_e_intake",
    "vitamin_b12_intake",
    "folate_intake",
    "calcium_intake",
    "iron_intake",
    "hemoglobin_levels",
    "serum_vitamin_d",
    "serum_vitamin_b12",
    "serum_folate",
]

categorical_feature_candidates = [
    "gender",
    "birth_country",
    "smoking_status",
    "alcohol_consumption",
    "exercise_level",
    "diet_type",
    "sun_exposure_type",
    "income_band",
    "latitude_band",
]

# Sanity check to ensure we have categorized all columns:
all_categorized_columns = set(personal_info_columns + symptom_columns + numeric_feature_candidates + categorical_feature_candidates + ['disease_diagnosis'])
uncategorized_columns = set(df.columns) - all_categorized_columns
if len(uncategorized_columns) > 0:
    print(f"Warning: The following columns were not categorized: {', '.join(uncategorized_columns)}")
else:
    print("All columns have been categorized:")
    print(f"  Personal info columns: {len(personal_info_columns)}")
    print(f"  Symptom columns: {len(symptom_columns)}")
    print(f"  Numeric feature candidates: {len(numeric_feature_candidates)}")
    print(f"  Categorical feature candidates: {len(categorical_feature_candidates)}")
    

# %% [markdown]
# Let's group all features by their data types and purpose:

# %% [markdown]
# ---
# ## C. Feature Understanding (Local Interpretation)

# %% [markdown]
# ### C.1 Explore Target Variable
#
# Save the name of column used as the target variable and call it `target_name`
#

# %%
# Based on the AT2 brief, the target column is the disease diagnosis label.
target_name = "disease_diagnosis"

# Are there any missing values in the target column?
missing_values_count = df[target_name].isna().sum()
print(f"Missing values in target column '{target_name}': {missing_values_count}")

# Count occurrences of each class in the target column and calculate their share of the total dataset:
target_summary = (
    df[target_name]
    .value_counts(dropna=False)
    .rename_axis(target_name)
    .reset_index(name="count")
)
target_summary["share"] = target_summary["count"] / target_summary["count"].sum()
target_summary["share"] = target_summary["share"].round(3).mul(100).astype(str) + "%"
display(target_summary)

# Plot for visualizing the distribution of the target variable:
target_chart = (
    alt.Chart(target_summary)
    .mark_bar()
    .encode(
        x=alt.X(f"{target_name}:N", sort="-y", title="Disease diagnosis"),
        y=alt.Y("count:Q", title="Patients"),
        tooltip=[
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("count:Q", title="Count"),
            alt.Tooltip("share:Q", title="Share", format=".1%"),
        ],
    )
    .properties(width=650, height=320, title="Target class distribution")
)
display(target_chart)

# %% [markdown]
# Get the definitions of these diseases from Wikipedia:

# %%
from wikipedia.exceptions import DisambiguationError, PageError
import textwrap

wiki_map = {
    "Rickets_Osteomalacia": "Rickets"
}

for disease in df[target_name].dropna().unique():
    query = wiki_map.get(disease, disease).replace("_", " ")

    print(f"Definition of {disease}:")
    try:
        summary = wikipedia.summary(query, sentences=7, auto_suggest=False)
        print(textwrap.fill(summary, width=140))
    except DisambiguationError as e:
        print(f"Disambiguation: {e.options[:5]}")
    except PageError:
        print(f"No Wikipedia page found for '{query}'.")
    except Exception as e:
        print(f"Error retrieving definition: {e}")
    print()

# %%
target_insights = """
- There are 5 classes in the target variable: Healthy and 4 disease classes (Anemia, Rickets Osteomalacia, Night Blindness and Scurvy).
- The dataset is fully labeled, with no missing values in the target variable.
- The target variable is imbalanced, with the classes Healthy, Anemia and Osteomalacia having between 36% and 25% each and Night Blindness and Scurvy having only 4.6% and 3.0% respectively.
- We thus have two rare classes (Night Blindness and Scurvy), which together make up only about 7.6% of the dataset. This needs particular care during metric/model evaluation to prevent chosing metrics which
  do not consider the rare diseases sufficiently. For example, accuracy may reach over 90% and still misclassify all cases of the two rare diseases. 
  When designing our target metrics we thus must therefore also consider other metrics such as recall or F1-score.
- Classes are encoded mutually exclusively in the dataset, even though in reality a patient could potentially have multiple diseases at the same time. There is no way for us to know
  which disease was encoded for cases where patients were suffering from multiple diseases.

Looking up the definitions of the diseases on Wikipedia be find the following associations:

- Rickets Osteomalacia is associated with Vitamin D deficiency.
- Anemia is associated with Iron deficiency.
- Scurvy is associated with Vitamin C deficiency.
- Night Blindness is associated with Vitamin A deficiency.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='target_insights', value=target_insights)

# %% [markdown]
# ### C.2 Explore Feature of Interest `\<put feature name here\>`
#
# > You can add more cells in this section

# %%
feature_1_name = "bmi"


def analyse_feature(df, feature_name, target_name):


    print(f"--- {feature_name} ---")
    display(df[[feature_name, target_name]].head())

    if pd.api.types.is_numeric_dtype(df[feature_name]):
        display(df.groupby(target_name)[feature_name].describe().round(2))

        chart = (
            alt.Chart(df.dropna(subset=[feature_name, target_name]))
            .mark_boxplot(extent=1.5)
            .encode(
                x=alt.X(f"{target_name}:N", sort="-y", title="Disease diagnosis"),
                y=alt.Y(f"{feature_name}:Q", title=feature_name),
                color=alt.Color(f"{target_name}:N", legend=None),
                tooltip=[target_name, feature_name],
            )
            .properties(width=650, height=320, title=f"{feature_name} by diagnosis")
        )
    else:
        summary = (
            df[[feature_name, target_name]]
            .fillna({feature_name: "Missing"})
            .groupby([feature_name, target_name])
            .size()
            .reset_index(name="count")
        )
        display(summary.sort_values("count", ascending=False).head(20))

        chart = (
            alt.Chart(summary)
            .mark_bar()
            .encode(
                x=alt.X(f"{feature_name}:N", sort="-y", title=feature_name, axis=alt.Axis(labelAngle=-35)),
                y=alt.Y("count:Q", title="Patients"),
                color=alt.Color(f"{target_name}:N", title="Diagnosis"),
                tooltip=[feature_name, target_name, "count"],
            )
            .properties(width=650, height=320, title=f"{feature_name} by diagnosis")
        )

    display(chart)


analyse_feature(df, feature_1_name, target_name)

# %%
feature_1_insights = """
Focus on whether BMI distribution differs by diagnosis class, whether there are outliers,
and whether the relationship looks clinically plausible or confounded.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_1_insights', value=feature_1_insights)

# %% [markdown]
# ### C.3 Explore Feature of Interest `\<put feature name here\>`
#
# > You can add more cells in this section

# %%
feature_2_name = "sun_exposure_type"
analyse_feature(df, feature_2_name, target_name)

# %%

feature_2_insights = """
Focus on class balance within each exposure group, sparse categories, and whether this
feature could help distinguish vitamin-D-related diagnoses.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown]
# ### C.4 Explore Feature of Interest `\<put feature name here\>`
#
# > You can add more cells in this section

# %%
feature_3_name = "symptoms_count"
analyse_feature(df, feature_3_name, target_name)

# %%

feature_3_insights = """
Focus on whether symptom burden separates classes, whether the variable is skewed,
and whether it may overlap with the binary symptom flags.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_3_insights', value=feature_3_insights)

# %% [markdown]
# ### C.n Explore Feature of Interest `\<put feature name here\>`
#
# > You can add more cells related to other feeatures in this section

# %%
other_features_of_interest = [
    feature
    for feature in (
        numeric_feature_candidates
        + categorical_feature_candidates
        + binary_symptom_columns
    )
    if feature in df.columns and feature not in {feature_1_name, feature_2_name, feature_3_name}
]

pd.Series(other_features_of_interest, name="other_features_of_interest")

# %%

feature_n_insights = """
Promising follow-up features from the brief include vitamin intake variables, serum markers,
and the binary symptom indicators. These are likely to be strong modelling candidates after
checking missingness, cardinality, and overlap with engineered aggregate features.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_n_insights', value=feature_n_insights)

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=a4128b35-8840-419e-91c2-cb942fdab614' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

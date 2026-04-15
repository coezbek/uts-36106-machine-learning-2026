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
# ### C.2 Helper Functions for Feature Review
#
# These helper functions keep the feature sections concise and ensure each review uses a consistent visual format.

# %%
diagnosis_order = df[target_name].value_counts().index.tolist()
binary_symptom_columns = [col for col in symptom_columns if col != "symptoms_count"]


def display_missing_summary(columns):
    missing_summary = pd.DataFrame(
        {
            "feature": columns,
            "missing_count": [df[col].isna().sum() for col in columns],
            "missing_share": [df[col].isna().mean() for col in columns],
        }
    )
    missing_summary["missing_share"] = (missing_summary["missing_share"] * 100).round(2).astype(str) + "%"
    display(missing_summary)


def combine_missing_and_unknown(series):
    return series.fillna("Unknown")


def plot_numeric_boxplots(features, title, columns=2):
    plot_df = df.melt(
        id_vars=[target_name],
        value_vars=features,
        var_name="feature",
        value_name="value",
    ).dropna(subset=["value"])

    chart = (
        alt.Chart(plot_df)
        .mark_boxplot(extent=1.5)
        .encode(
            x=alt.X(f"{target_name}:N", sort=diagnosis_order, title="Disease diagnosis"),
            y=alt.Y("value:Q", title="Value"),
            color=alt.Color(f"{target_name}:N", legend=None),
            column=alt.Column("feature:N", title=None, spacing=15),
        )
        .properties(width=160, height=260, title=title)
    )
    display(chart)


def plot_numeric_histogram(feature_name, title):
    chart = (
        alt.Chart(df.dropna(subset=[feature_name, target_name]))
        .mark_bar(opacity=0.7)
        .encode(
            x=alt.X(f"{feature_name}:Q", bin=alt.Bin(maxbins=35), title=feature_name),
            y=alt.Y("count():Q", title="Patients"),
            color=alt.Color(f"{target_name}:N", sort=diagnosis_order, title="Diagnosis"),
            tooltip=[
                alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
                alt.Tooltip("count():Q", title="Count"),
            ],
        )
        .properties(width=650, height=320, title=title)
    )
    display(chart)


def plot_categorical_share_chart(feature_name, title, top_n=None):
    summary = (
        df[[feature_name, target_name]]
        .assign(**{feature_name: combine_missing_and_unknown(df[feature_name])})
        .groupby([feature_name, target_name])
        .size()
        .reset_index(name="count")
    )
    summary["diagnosis_total"] = summary.groupby(target_name)["count"].transform("sum")
    summary["share_within_diagnosis"] = summary["count"] / summary["diagnosis_total"]

    order = (
        summary.groupby(feature_name)["count"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )
    if top_n is not None:
        order = order[:top_n]
        summary = summary[summary[feature_name].isin(order)]

    display(summary.sort_values(["count", feature_name], ascending=[False, True]).head(20))

    chart = (
        alt.Chart(summary)
        .mark_bar()
        .encode(
            x=alt.X(
                "share_within_diagnosis:Q",
                title="Share within diagnosis",
                axis=alt.Axis(format="%"),
            ),
            y=alt.Y(
                f"{target_name}:N",
                sort=diagnosis_order,
                title="Disease diagnosis",
            ),
            color=alt.Color(
                f"{feature_name}:N",
                sort=order,
                title=feature_name,
            ),
            row=alt.Row(f"{feature_name}:N", sort=order, title=None),
            tooltip=[
                alt.Tooltip(f"{feature_name}:N", title=feature_name),
                alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
                alt.Tooltip("count:Q", title="Count"),
                alt.Tooltip("diagnosis_total:Q", title="Diagnosis total"),
                alt.Tooltip("share_within_diagnosis:Q", title="Share", format=".1%"),
            ],
        )
        .properties(width=520, height=65, title=title)
    )
    display(chart)

def plot_categorical_normalized(feature_name, title, sort_order=None):
    chart = (
        alt.Chart(df.dropna(subset=[feature_name]))
        .mark_bar()
        .encode(
            x=alt.X(f"count():Q", stack="normalize", title="Proportion", axis=alt.Axis(format="%")),
            y=alt.Y(f"{target_name}:N", sort=diagnosis_order, title="Diagnosis"),
            color=alt.Color(f"{feature_name}:N", sort=sort_order, title=feature_name),
            tooltip=[
                alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
                alt.Tooltip(f"{feature_name}:N", title=feature_name),
                alt.Tooltip("count():Q", title="Patients")
            ]
        )
        .properties(width=600, height=200, title=title)
    )
    display(chart)


def display_categorical_mix(feature_name, top_n=None):
    feature_series = combine_missing_and_unknown(df[feature_name])
    summary = (
        pd.crosstab(df[target_name], feature_series, dropna=False)
        .reindex(index=diagnosis_order)
    )
    if top_n is not None:
        top_categories = feature_series.value_counts().head(top_n).index.tolist()
        summary = summary[top_categories]

    summary_with_n = summary.copy()
    summary_with_n.index = [f"{idx} (n={int(summary.loc[idx].sum())})" for idx in summary.index]
    display(summary_with_n)

    for diagnosis in summary.index:
        total = int(summary.loc[diagnosis].sum())
        parts = [
            f"{category}: {summary.loc[diagnosis, category] / total:.1%} (n={int(summary.loc[diagnosis, category])})"
            for category in summary.columns
        ]
        print(f"{diagnosis} patients (n={total}) have " + ", ".join(parts) + ".")


def plot_symptom_prevalence(symptom_features, title):
    symptom_rates = (
        df.melt(
            id_vars=[target_name],
            value_vars=symptom_features,
            var_name="symptom",
            value_name="present",
        )
        .groupby([target_name, "symptom"])["present"]
        .mean()
        .reset_index()
    )

    display(symptom_rates.pivot(index="symptom", columns=target_name, values="present").round(3))

    chart = (
        alt.Chart(symptom_rates)
        .mark_rect()
        .encode(
            x=alt.X(f"{target_name}:N", sort=diagnosis_order, title="Disease diagnosis"),
            y=alt.Y("symptom:N", title="Symptom"),
            color=alt.Color("present:Q", title="Rate", scale=alt.Scale(scheme="oranges")),
            tooltip=[
                alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
                alt.Tooltip("symptom:N", title="Symptom"),
                alt.Tooltip("present:Q", title="Rate", format=".1%"),
            ],
        )
        .properties(width=650, height=260, title=title)
    )
    display(chart)



# %% [markdown]
# ### C.3 Explore Feature 1: Identifier Columns (`customer_id`, `patient_id`, `phone`)
#
# First we have to explore the identifier columns. In particular, we must check if we have duplicate data, because during the global interpretation we say 5800 patient_ids and rows, but only 5000 unique customer_ids. Are these patients with multiple measurements or duplicates? Full_name, emails and phone numbers point to only around 3,900 to 4,000 different people.

# %%
feature_1_name = "customer_id, patient_id, phone, other PII"

# First check if there are any duplicated rows in the dataset:
number_of_duplicates = df.duplicated().sum()
print(f"Total number of duplicated rows in the dataset: {number_of_duplicates}")
# Result is 0 => no exact duplicates when considering all columns, including patient_id.

# In case we remove at patient_id, how many rows are duplicates?
number_of_duplicates = df.drop(columns=['patient_id']).duplicated().sum()
print(f"Total number of duplicated rows in the dataset when ignoring 'patient_id': {number_of_duplicates}")
# Result is 800 => We do have 800 rows in the dataset which just have a different patient_id.

# These duplicate rows would cause bias in our analysis, we must remove them.
df_clean = df.drop_duplicates(subset=[col for col in df.columns if col != 'patient_id'], keep='first').reset_index(drop=True)

# How about phone numbers / emails / full names? There are 4000 unique of those, but 5000 customer_ids.
# Or in other words if we just look at the clinical columns, how many duplicates do we have?
number_of_duplicates = df_clean.drop(columns=personal_info_columns).duplicated().sum()
print(f"Total number of duplicated rows in the dataset when looking only at clinical columns: {number_of_duplicates}")

# Result is 0 => So the clinical values aren't duplicated.

# Let's just check for one PII to make sure:
shared_phones_df = df_clean.groupby('phone').filter(lambda x: x['patient_id'].nunique() > 1)

# Display how the synthetic data generator recycled the PII
display_cols = ['customer_id', 'phone', 'full_name', 'email', 'age', 'gender', 'birth_country', 'vitamin_a_intake', 'vitamin_c_intake', 'disease_diagnosis']

print("3 sample rows of phone numbers that are shared by two patient_ids. Is it the same person?")
display(shared_phones_df[display_cols].sort_values('phone').head(6).T)

# Result: No, the values differ in every aspect.

# %%
feature_1_insights = """
- The dataset contains 5,800 rows and 5,800 unique 'patient_id' values, which suggests that 'patient_id' is likely an artificial row identifier rather than a true person identifier.
- Looking at 'customer_id' revealed that there are 800 duplicate patient IDs, and in those duplicates all other personal information and clinical values are the same, except for the patient_id. 
  This means that these 800 rows are likely duplicates of the same patients, with only the patient_id being different.
- We repeat the analysis with phone numbers, but here data is unique despite phone numbers being shared, which indicates that the PII is likely synthetic and carries no real information about the patients.
  During data preparation we will remove it.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_1_insights', value=feature_1_insights)

# %% [markdown]
# ### Pre-computation: Enforce Ordinal Categories
# Before plotting, we must ensure Pandas understands the logical order of our ordinal categorical variables so the machine learning models (and our charts) interpret the progression correctly.

# %%
# Unify missing values into 'Unknown' for these columns, then apply strict ordinal logic
ordinal_mappings = {
    "exercise_level": ["Sedentary", "Light", "Moderate", "Active", "Unknown"],
    "income_band": ["Low", "Middle", "High", "Unknown"],
    "latitude_band": ["Low", "Mid", "High", "Unknown"],
    "sun_exposure_type": ["Low", "Moderate", "High", "Unknown"]
}

for col, order in ordinal_mappings.items():
    if col in df.columns:
        df[col] = df[col].fillna("Unknown") # Treat actual NaNs as Unknowns for now
        df[col] = pd.Categorical(df[col], categories=order, ordered=True)

# %% [markdown]
# ### C.4 Explore Feature 2: Demographics (`age`, `gender`, `birth_country`)

# %%
feature_2_name = "age, gender, birth_country"

display(df.groupby(target_name)["age"].describe().round(2))
plot_numeric_boxplots(["age"], "Age distribution by diagnosis")
display_categorical_mix("gender")
plot_categorical_normalized("gender", "Gender proportion within each diagnosis")
display_categorical_mix("birth_country", top_n=13)
plot_categorical_normalized("birth_country", "Birth-country proportion within each diagnosis")

# %%
feature_2_insights = """
- **Predictive Power:** `age` shows strong separation (e.g., Healthy patients are uniformly older, while diseases like Rickets feature much younger populations). However, this hard cutoff (e.g., no healthy children) is a synthetic data artifact. The model will likely rely heavily on `age`, but we must be cautious of bias. 
- **Predictive Power:** `gender` proportions are almost perfectly 50/50 across all disease classes, meaning it holds virtually zero predictive power.
- **Data Engineering:** `birth_country` is heavily skewed towards 'AU'. Rare countries (like 'FR' with 1 patient) will cause overfitting or errors during One-Hot Encoding. 
- **Action:** We should group infrequent `birth_country` categories into an 'Other' bucket during preprocessing to improve model stability.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown]
# ### C.5 Explore Feature 3: Patient Location (`state`, `postcode`)

# %%
feature_3_name = "state, postcode"

display_categorical_mix("state")
plot_categorical_normalized("state", "State proportion within each diagnosis")
display(df['postcode'].describe().round(2))

# %%
feature_3_insights = """
- **Predictive Power:** The normalized bar chart reveals that `state` distributions are practically identical across all target classes. Being from a specific state does not increase the likelihood of a specific nutritional disease in this dataset.
- **Data Quality (Postcode):** `postcode` is technically a numerical feature but conceptually categorical. With a massive range and thousands of unique values, passing it raw to an ML model will cause extreme noise and overfitting.
- **Action:** Given the lack of separation in `state` and the high cardinality of `postcode`, both features should be dropped or heavily binned. They serve more as synthetic geographical flavor than clinical drivers.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_3_insights', value=feature_3_insights)

# %% [markdown]
# ### C.6 Explore Feature 4: General Health Measure (`bmi`)

# %%
feature_4_name = "bmi"

display(df.groupby(target_name)["bmi"].describe().round(2))
plot_numeric_boxplots(["bmi"], "BMI by diagnosis")

# %%
feature_4_insights = """
- **Predictive Power:** The boxplots show massive overlap across all 5 classes. The medians and interquartile ranges are practically identical (averaging ~26). 
- **Conclusion:** BMI is a poor standalone separator for these specific nutritional deficiencies. The model will likely assign a low feature importance to it. 
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_4_insights', value=feature_4_insights)

# %% [markdown]
# ### C.7 Explore Feature 5: Lifestyle Factors (`smoking_status`, `alcohol_consumption`, `exercise_level`, `diet_type`)

# %%
feature_5_name = "smoking_status, alcohol_consumption, exercise_level, diet_type"

display_missing_summary(["smoking_status", "alcohol_consumption", "exercise_level", "diet_type"])
plot_categorical_normalized("smoking_status", "Smoking-status proportion within each diagnosis")
plot_categorical_normalized("alcohol_consumption", "Alcohol proportion within each diagnosis")
plot_categorical_normalized("exercise_level", "Exercise proportion within each diagnosis")
plot_categorical_normalized("diet_type", "Diet-type proportion within each diagnosis")

# %%
feature_5_insights = """
- **Missingness:** `alcohol_consumption` has a massive 33.6% missing rate (NaN). `diet_type`, `smoking_status`, and `exercise_level` also have missing values alongside explicit "Unknown" text categories. We must unify NaNs into a single "Unknown" category during imputation to prevent data leakage.
- **Predictive Power:** `diet_type` is highly predictive. Vegans show a massive spike in Anemia (likely B12/Iron related) and Rickets (Vitamin D related), aligning perfectly with clinical logic.
- **Action:** Ordinal features (`exercise_level`) have been explicitly sorted. We will impute missing values as a new category ("Unknown") rather than dropping rows, as dropping 33% of the data would destroy our minority target classes.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_5_insights', value=feature_5_insights)

# %% [markdown]
# ### C.8 Explore Feature 6: Exposure and Context (`sun_exposure_type`, `income_band`, `latitude_band`)

# %%
feature_6_name = "sun_exposure_type, income_band, latitude_band"

display_missing_summary(["sun_exposure_type", "income_band", "latitude_band"])
plot_categorical_normalized("sun_exposure_type", "Sun-exposure proportion within each diagnosis")
plot_categorical_normalized("income_band", "Income-band proportion within each diagnosis")
plot_categorical_normalized("latitude_band", "Latitude-band proportion within each diagnosis")

# %%
feature_6_insights = """
- **Predictive Power:** `sun_exposure_type` clearly correlates with Rickets/Osteomalacia (patients with 'Low' exposure make up a much larger portion of this class), validating the clinical link to Vitamin D synthesis.
- **Missingness:** Missing shares are relatively low (around 2-3%). 
- **Action:** Ensure these are treated as ordinal categories in the pipeline (Low -> Middle -> High) to preserve their continuous logical relationships for tree-based models.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_6_insights', value=feature_6_insights)

# %% [markdown]
# ### C.9 Explore Feature 7: Vitamin Intake Measures (`vitamin_a_intake`, `vitamin_c_intake`, `vitamin_d_intake`, `vitamin_e_intake`)

# %%
feature_7_name = "vitamin_a_intake, vitamin_c_intake, vitamin_d_intake, vitamin_e_intake"

display(df.groupby(target_name)[["vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake"]].describe().round(2))
plot_numeric_boxplots(
    ["vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake"],
    "Vitamin intake distributions by diagnosis",
)

# %%
feature_7_insights = """
- **Predictive Power:** Massive predictive potential. The boxplots show clear, severe drops in specific intakes mapping directly to diseases (e.g., drastically lower Vitamin C in Scurvy patients; lower Vitamin A in Night Blindness).
- **Data Quality Anomalies:** There are physically impossible **negative values** in multiple intake categories (e.g., Vitamin D minimum is -24.2). This is a known issue with numerical generation in synthetic datasets.
- **Action:** Since we cannot consume negative food, these values are mathematically invalid. During preparation, we must clip/cap all nutritional intake variables at a minimum of `0.0` or treat negative values as NaNs requiring imputation.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_7_insights', value=feature_7_insights)

# %% [markdown]
# ### C.10 Explore Feature 8: Mineral and Related Intake Measures (`vitamin_b12_intake`, `folate_intake`, `calcium_intake`, `iron_intake`)

# %%
feature_8_name = "vitamin_b12_intake, folate_intake, calcium_intake, iron_intake"

display(df.groupby(target_name)[["vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake"]].describe().round(2))
plot_numeric_boxplots(
    ["vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake"],
    "Mineral and related intake distributions by diagnosis",
)

# %%
feature_8_insights = """
- **Predictive Power:** Strong clinical separation. Anemia patients show significantly lower medians for Iron and Vitamin B12 intake compared to Healthy patients.
- **Data Quality Anomalies:** Once again, physically impossible negative values appear across `calcium_intake`, `iron_intake`, and `b12`. 
- **Action:** Similar to the vitamin intakes, these must be treated as synthetic errors and handled via clipping to `0.0` or imputation during the data preparation phase.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_8_insights', value=feature_8_insights)

# %% [markdown]
# ### C.11 Explore Feature 9: Blood and Serum Markers (`hemoglobin_levels`, `serum_vitamin_d`, `serum_vitamin_b12`, `serum_folate`)

# %%
feature_9_name = "hemoglobin_levels, serum_vitamin_d, serum_vitamin_b12, serum_folate"

display(df.groupby(target_name)[["hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate"]].describe().round(2))
plot_numeric_boxplots(
    ["hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate"],
    "Blood and serum-marker distributions by diagnosis",
)

# %%
feature_9_insights = """
- **Predictive Power:** Serum and blood markers are the strongest clinical ground truths. Hemoglobin separates Anemia perfectly from the rest of the dataset. Serum Vitamin D separates Rickets almost completely. 
- **Data Quality Anomalies:** Impossible negative values exist in serum levels (e.g., `serum_vitamin_b12` dropping to -201.3). 
- **Action:** These features will likely dominate model feature importance. The negative anomalies must be addressed, but scaling (e.g., StandardScaler or RobustScaler) will also be required because the ranges differ wildly (e.g., Hemoglobin is ~13, B12 is ~250).
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_9_insights', value=feature_9_insights)

# %% [markdown]
# ### C.12 Explore Feature 10: Symptoms (`symptoms_count` and binary symptom indicators)

# %%
feature_10_name = "symptoms_count and binary symptom indicators"

display(df.groupby(target_name)["symptoms_count"].describe().round(2))
plot_numeric_boxplots(["symptoms_count"], "Symptom-count distribution by diagnosis")
plot_symptom_prevalence(binary_symptom_columns, "Symptom prevalence by diagnosis")

# %%
feature_10_insights = """
- **Predictive Power:** The heatmap shows incredible separation. 100% of Night Blindness patients have `has_night_blindness`. 100% of Scurvy patients have `has_bleeding_gums`. 
- **Risk of Target Leakage:** The correlation here is so absolute that it borders on target leakage (where the symptom *is* the diagnosis). If a model uses `has_bleeding_gums`, it doesn't need to learn any complex biology—it just maps the symptom to the class. 
- **Action:** While we will keep these features, we must monitor if they cause the model to perform "too well" (100% accuracy). `symptoms_count` is a useful aggregate feature that provides disease burden without explicitly giving away the disease type.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_10_insights', value=feature_10_insights)

# %% [markdown]
# ### C.14 Summary of Feature Coverage

# %%
all_reviewed_features = [
    "customer_id",
    "patient_id",
    "phone",
    "age",
    "gender",
    "birth_country",
    "state",
    "postcode",
    "bmi",
    "smoking_status",
    "alcohol_consumption",
    "exercise_level",
    "diet_type",
    "sun_exposure_type",
    "income_band",
    "latitude_band",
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
    "symptoms_count",
] + binary_symptom_columns

review_coverage = pd.DataFrame(
    {
        "reviewed_feature": sorted(all_reviewed_features),
    }
)
display(review_coverage)

# %%
feature_n_insights = """
**Overall Strategic Takeaways for Data Preparation & Modeling:**
1. **Deduplication & PII:** The dataset must be deduplicated (ignoring `patient_id`) down to 5,000 distinct rows. All PII/Identifiers must be dropped as they are recycled synthetic artifacts.
2. **Missing Data:** Significant missing data exists in lifestyle features (`alcohol_consumption`, `diet_type`). We will impute these strategically (e.g., treating them as an "Unknown" class) to preserve the rare target diseases.
3. **Data Quality Errors:** All nutritional and serum markers containing impossible negative floats must be clipped to `0` or treated as nulls. 
4. **Feature Engineering:** High-cardinality nominals (`birth_country`, `postcode`) will require grouping or dropping. Ordinal categories must be formally encoded.
5. **Predictive Drivers:** The models will likely rely heavily on explicit laboratory results (Serum, Hemoglobin), direct dietary factors (Veganism), and explicit symptom flags.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_n_insights', value=feature_n_insights)
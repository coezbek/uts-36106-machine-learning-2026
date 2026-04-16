# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     formats: ipynb,py:percent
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
    """Print a table of missing-value counts and shares for the given columns."""
    missing_summary = pd.DataFrame(
        {
            "feature": columns,
            "missing_count": [df[col].isna().sum() for col in columns],
            "missing_share": [df[col].isna().mean() for col in columns],
        }
    )
    missing_summary["missing_share"] = (missing_summary["missing_share"] * 100).round(2).astype(str) + "%"
    display(missing_summary)


def display_categorical_mix(feature_name, top_n=None):
    """
    Print a cross-tabulation of diagnosis × category, then one plain-text
    sentence per diagnosis summarising the category breakdown.
    NaN values are treated as 'Unknown'. top_n limits to the N most frequent categories.
    """
    feature_series = df[feature_name].fillna("Unknown")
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
    """Heatmap of symptom prevalence: x = symptom, y = diagnosis, colour = mean presence rate."""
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


def plot_data_quality(features, title):
    """Stacked bar chart showing valid / missing / negative (impossible) share per feature."""
    records = []
    any_not_valid = False
    for feat in features:
        n = len(df)
        n_missing = int(df[feat].isna().sum())
        if df[feat].dtype in ["int64", "float64"]:
            n_negative = int((df[feat].dropna() < 0).sum())
        else:
            n_negative = 0
        n_valid = n - n_missing - n_negative
        if n_valid < n:
            any_not_valid = True
        records.extend([
            {"feature": feat, "status": "valid",    "sort_key": 0, "share": n_valid    / n},
            {"feature": feat, "status": "missing",  "sort_key": 1, "share": n_missing  / n},
            {"feature": feat, "status": "negative", "sort_key": 2, "share": n_negative / n},
        ])

    if any_not_valid:
        quality_df = pd.DataFrame(records)

        chart = (
            alt.Chart(quality_df)
            .mark_bar()
            .encode(
                y=alt.Y("feature:N", title=None, sort=features),
                x=alt.X(
                    "share:Q",
                    stack=True,
                    title="Share of rows",
                    axis=alt.Axis(format="%"),
                    scale=alt.Scale(domain=[0, 1]),
                ),
                color=alt.Color(
                    "status:N",
                    scale=alt.Scale(
                        domain=["valid", "missing", "negative"],
                        range=["#4dac26", "#f1a340", "#d01c8b"],
                    ),
                    title="Status",
                ),
                order=alt.Order("sort_key:Q"),
                tooltip=[
                    alt.Tooltip("feature:N", title="Feature"),
                    alt.Tooltip("status:N", title="Status"),
                    alt.Tooltip("share:Q", title="Share", format=".2%"),
                ],
            )
            .properties(width=550, height=max(60, len(features) * 35), title=title)
        )
        display(chart)
    else:
        print("No missing or negative values found in the selected features.")


def plot_numeric_per_disease(features, title, bandwidth_factor=0.3):
    """
    For each disease class: one vconcat chart with one row per feature.
    Each row shows a KDE density curve (for that feature only) with a boxplot pinned at
    a fixed pixel position near the bottom. A red dashed line marks x=0.

    vconcat + per-feature-filtered data avoids the transform_density+facet interaction bug
    where transform_joinaggregate pushes all features' densities into every facet panel.
    y=alt.value(px) pins the boxplot at an absolute pixel position regardless of the density scale.
    """
    # Tableau-10 colour palette — one colour per feature, consistent across all disease panels
    _palette = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759", "#76b7b2",
                "#edc948", "#b07aa1", "#ff9da7", "#9c755f", "#bab0ac"]
    color_map = {feat: _palette[i % len(_palette)] for i, feat in enumerate(features)}

    panel_h = 80   # px per feature row
    panel_w = 500
    box_y   = panel_h - 12  # boxplot centre: 12 px from the bottom of the panel

    for disease in diagnosis_order:
        disease_df = (
            df[df[target_name] == disease]
            .melt(
                id_vars=[target_name],
                value_vars=features,
                var_name="feature",
                value_name="value",
            )
            .dropna(subset=["value"])
        )
        n = int((df[target_name] == disease).sum())

        rows = []
        for feat in features:
            color = color_map[feat]
            feat_df = disease_df[disease_df["feature"] == feat]

            # Scott's bandwidth scaled by bandwidth_factor: 1.0 = default Scott, 0.5 = less smooth
            vals = feat_df["value"].dropna()
            scott_bw = 1.06 * vals.std() * len(vals) ** (-0.2)
            bw = float(scott_bw * bandwidth_factor)

            # KDE density area for this one feature
            density = (
                alt.Chart(feat_df)
                .transform_density("value", as_=["value", "density"], bandwidth=bw)
                .mark_area(opacity=0.5, color=color, line={"color": color, "strokeWidth": 1.5})
                .encode(
                    x=alt.X("value:Q", title="Value"),
                    y=alt.Y("density:Q", axis=None),
                )
            )

            # Boxplot pinned at a fixed pixel distance from the top (alt.value bypasses scales)
            box = (
                alt.Chart(feat_df)
                .mark_boxplot(extent=1.5, size=12, color=color)
                .encode(
                    x=alt.X("value:Q"),
                    y=alt.value(box_y),
                )
            )

            # Red dashed rule at x=0 (impossible-negative boundary)
            zero_line = (
                alt.Chart(pd.DataFrame({"x": [0]}))
                .mark_rule(color="red", strokeDash=[4, 2], size=1.5)
                .encode(x="x:Q")
            )

            row_chart = (
                alt.layer(density, zero_line, box)
                .properties(
                    width=panel_w,
                    height=panel_h,
                    title=alt.TitleParams(text=feat, anchor="start", fontSize=11),
                )
            )
            rows.append(row_chart)

        disease_chart = (
            alt.vconcat(*rows)
            .resolve_scale(x="independent")
            .properties(title=f"{disease}  (n={n})")
        )
        display(disease_chart)


def plot_categorical_heatmap(feature_name, title, sort_order=None, top_n=None):
    """
    Heatmap: x = category value, y = diagnosis, colour = share of that diagnosis with that value.
    Much easier to compare across diagnoses than a stacked bar chart.
    top_n restricts to the N most frequent category values (useful for high-cardinality features).
    """
    col_series = df[feature_name].fillna("Unknown")

    if top_n is not None:
        top_cats = col_series.value_counts().head(top_n).index.tolist()
        mask = col_series.isin(top_cats)
        col_series = col_series[mask]
        target_series = df.loc[mask, target_name]
    else:
        target_series = df[target_name]

    summary = (
        pd.DataFrame({feature_name: col_series, target_name: target_series})
        .groupby([feature_name, target_name])
        .size()
        .reset_index(name="count")
    )
    summary["diagnosis_total"] = summary.groupby(target_name)["count"].transform("sum")
    summary["share"] = summary["count"] / summary["diagnosis_total"]

    if sort_order is None:
        sort_order = (
            summary.groupby(feature_name)["count"]
            .sum()
            .sort_values(ascending=False)
            .index.tolist()
        )

    xy = dict(
        x=alt.X(f"{feature_name}:N", sort=sort_order, title=feature_name),
        y=alt.Y(f"{target_name}:N", sort=diagnosis_order, title="Diagnosis"),
    )
    base = alt.Chart(summary)

    rect = base.mark_rect().encode(
        **xy,
        color=alt.Color(
            "share:Q",
            title="Share within\ndiagnosis",
            scale=alt.Scale(scheme="blues"),
        ),
        tooltip=[
            alt.Tooltip(f"{feature_name}:N", title=feature_name),
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("count:Q", title="Count"),
            alt.Tooltip("diagnosis_total:Q", title="Diagnosis total"),
            alt.Tooltip("share:Q", title="Share", format=".1%"),
        ],
    )

    text = base.mark_text(fontSize=9, baseline="middle").encode(
        **xy,
        text=alt.Text("share:Q", format=".0%"),
        color=alt.condition(
            alt.datum.share > 0.5,
            alt.value("white"),
            alt.value("#333333"),
        ),
    )

    chart = (rect + text).properties(
        width=max(45 * len(sort_order), 200),
        height=160,
        title=title + ("" if top_n is None else f"  (top {top_n} shown)"),
    )
    display(chart)


def plot_categorical_deviation_heatmap(feature_name, title, top_n=None):
    """
    Diverging heatmap: each cell shows how much a category's disease rate deviates
    from the overall population average for that disease.
    Red  = elevated rate  (more of this disease than average in this category)
    Blue = suppressed rate (less of this disease than average)
    White/light = at the population average
    Useful for high-cardinality features dominated by one category (e.g. birth_country, state)
    where the absolute heatmap just shows the dominant category everywhere.
    """
    col_series = df[feature_name].fillna("Unknown")

    if top_n is not None:
        top_cats = col_series.value_counts().head(top_n).index.tolist()
        mask = col_series.isin(top_cats)
        col_series = col_series[mask]
        target_series = df.loc[mask, target_name]
    else:
        target_series = df[target_name]

    combined = pd.DataFrame({feature_name: col_series, target_name: target_series})

    counts = combined.groupby([feature_name, target_name]).size().reset_index(name="count")
    cat_totals = combined.groupby(feature_name).size().reset_index(name="cat_total")
    counts = counts.merge(cat_totals, on=feature_name)
    counts["share"] = counts["count"] / counts["cat_total"]

    # Overall disease prevalence computed on the full dataset (not filtered by top_n)
    prev = df[target_name].value_counts(normalize=True)
    overall = pd.DataFrame({target_name: prev.index, "avg_prevalence": prev.values})

    summary = counts.merge(overall, on=target_name)
    summary["deviation"] = summary["share"] - summary["avg_prevalence"]

    sort_order = (
        combined.groupby(feature_name).size()
        .sort_values(ascending=False)
        .index.tolist()
    )

    max_abs = float(summary["deviation"].abs().max())
    threshold = max_abs * 0.5  # cells beyond this get white text

    xy = dict(
        x=alt.X(f"{feature_name}:N", sort=sort_order, title=feature_name),
        y=alt.Y(f"{target_name}:N", sort=diagnosis_order, title="Diagnosis"),
    )
    base = alt.Chart(summary)

    rect = base.mark_rect().encode(
        **xy,
        color=alt.Color(
            "deviation:Q",
            title="Deviation\nfrom average",
            scale=alt.Scale(scheme="redblue", domainMid=0,
                            domain=[-max_abs, max_abs]),
        ),
        tooltip=[
            alt.Tooltip(f"{feature_name}:N", title=feature_name),
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("count:Q", title="Count"),
            alt.Tooltip("cat_total:Q", title="Category total"),
            alt.Tooltip("share:Q", title="Actual share", format=".1%"),
            alt.Tooltip("avg_prevalence:Q", title="Average prevalence", format=".1%"),
            alt.Tooltip("deviation:Q", title="Deviation", format="+.1%"),
        ],
    )

    # Two text layers: white on dark cells, dark on light cells
    text_white = base.mark_text(fontSize=9, baseline="middle", color="white").encode(
        **xy,
        text=alt.Text("deviation:Q", format="+.0%"),
    ).transform_filter(f"abs(datum.deviation) >= {threshold}")

    text_dark = base.mark_text(fontSize=9, baseline="middle", color="#333333").encode(
        **xy,
        text=alt.Text("deviation:Q", format="+.0%"),
    ).transform_filter(f"abs(datum.deviation) < {threshold}")

    chart = (rect + text_white + text_dark).properties(
        width=max(45 * len(sort_order), 200),
        height=160,
        title=title + ("" if top_n is None else f"  (top {top_n} shown)"),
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
    "exercise_level":   ["Unknown", "Sedentary", "Light", "Moderate", "Active"],
    "income_band":      ["Unknown", "Low", "Middle", "High"],
    "latitude_band":    ["Unknown", "Low", "Mid", "High"],
    "sun_exposure_type":["Unknown", "Low", "Moderate", "High"],
}

for col, order in ordinal_mappings.items():
    if col in df.columns:
        df[col] = df[col].fillna("Unknown") # Treat actual NaNs as Unknowns for now
        df[col] = pd.Categorical(df[col], categories=order, ordered=True)

# %% [markdown]
# ### C.4 Explore Feature 2: Demographics (`age`, `gender`, `birth_country`)

# %%
feature_2_name = "age, gender, birth_country"

plot_data_quality(["age", "gender", "birth_country"], "Data quality: demographics")
display(df.groupby(target_name)["age"].describe().round(2))
plot_numeric_per_disease(["age"], "Age distribution within each diagnosis")
display_categorical_mix("gender")
plot_categorical_heatmap("gender", "Gender mix within each diagnosis")
display_categorical_mix("birth_country", top_n=13)
plot_categorical_deviation_heatmap("birth_country", "Birth-country deviation from average prevalence", top_n=10)

# %%
# <Student to fill after reviewing output>
feature_2_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown]
# ### C.5 Explore Feature 3: Patient Location (`state`, `postcode`)

# %%
feature_3_name = "state, postcode"

plot_data_quality(["state", "postcode"], "Data quality: location features")
display_categorical_mix("state")
plot_categorical_deviation_heatmap("state", "State deviation from average disease prevalence")
display(df['postcode'].describe().round(2))

# %%
# <Student to fill after reviewing output>
feature_3_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_3_insights', value=feature_3_insights)

# %% [markdown]
# ### C.6 Explore Feature 4: General Health Measure (`bmi`)

# %%
feature_4_name = "bmi"

plot_data_quality(["bmi"], "Data quality: BMI")
display(df.groupby(target_name)["bmi"].describe().round(2))
plot_numeric_per_disease(["bmi"], "BMI distribution within each diagnosis")

# %%
# <Student to fill after reviewing output>
feature_4_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_4_insights', value=feature_4_insights)

# %% [markdown]
# ### C.7 Explore Feature 5: Lifestyle Factors (`smoking_status`, `alcohol_consumption`, `exercise_level`, `diet_type`)

# %%
feature_5_name = "smoking_status, alcohol_consumption, exercise_level, diet_type"

plot_data_quality(["smoking_status", "alcohol_consumption", "exercise_level", "diet_type"], "Data quality: lifestyle features")
display_missing_summary(["smoking_status", "alcohol_consumption", "exercise_level", "diet_type"])
plot_categorical_heatmap("smoking_status", "Smoking-status mix within each diagnosis")
plot_categorical_heatmap("alcohol_consumption", "Alcohol mix within each diagnosis")
plot_categorical_heatmap(
    "exercise_level",
    "Exercise-level mix within each diagnosis",
    sort_order=["Unknown", "Sedentary", "Light", "Moderate", "Active"],
)
plot_categorical_heatmap("diet_type", "Diet-type mix within each diagnosis")

# %%
# <Student to fill after reviewing output>
feature_5_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_5_insights', value=feature_5_insights)

# %% [markdown]
# ### C.8 Explore Feature 6: Exposure and Context (`sun_exposure_type`, `income_band`, `latitude_band`)

# %%
feature_6_name = "sun_exposure_type, income_band, latitude_band"

plot_data_quality(["sun_exposure_type", "income_band", "latitude_band"], "Data quality: exposure features")
display_missing_summary(["sun_exposure_type", "income_band", "latitude_band"])
plot_categorical_heatmap(
    "sun_exposure_type",
    "Sun-exposure mix within each diagnosis",
    sort_order=["Unknown", "Low", "Moderate", "High"],
)
plot_categorical_heatmap(
    "income_band",
    "Income-band mix within each diagnosis",
    sort_order=["Unknown", "Low", "Middle", "High"],
)
plot_categorical_heatmap(
    "latitude_band",
    "Latitude-band mix within each diagnosis",
    sort_order=["Unknown", "Low", "Mid", "High"],
)

# %%
# <Student to fill after reviewing output>
feature_6_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_6_insights', value=feature_6_insights)

# %% [markdown]
# ### C.9 Explore Feature 7: Vitamin Intake Measures (`vitamin_a_intake`, `vitamin_c_intake`, `vitamin_d_intake`, `vitamin_e_intake`)
#
# > **Data quality note:** Vitamin intake values represent daily dietary consumption and cannot be negative.
# > Any value below 0 is a synthetic data artefact (a side-effect of the Gaussian noise used during generation)
# > and must be treated as invalid during preparation (clip to 0 or impute). The red vertical lines in the charts below mark x = 0.

# %%
feature_7_name = "vitamin_a_intake, vitamin_c_intake, vitamin_d_intake, vitamin_e_intake"

plot_data_quality(
    ["vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake"],
    "Data quality: vitamin intakes",
)
with pd.option_context("display.max_columns", None, "display.width", 120):
    display(
        df.groupby(target_name)[["vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake"]]
        .agg(["min", "mean", "median", "max", "std"])
        .round(1)
        .T
    )
plot_numeric_per_disease(
    ["vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake"],
    "Vitamin intake distributions within each diagnosis",
)

# %%
# <Student to fill after reviewing output>
feature_7_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_7_insights', value=feature_7_insights)

# %% [markdown]
# ### C.10 Explore Feature 8: Mineral and Related Intake Measures (`vitamin_b12_intake`, `folate_intake`, `calcium_intake`, `iron_intake`)

# %%
feature_8_name = "vitamin_b12_intake, folate_intake, calcium_intake, iron_intake"

plot_data_quality(
    ["vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake"],
    "Data quality: mineral and B-vitamin intakes",
)
with pd.option_context("display.max_columns", None, "display.width", 120):
    display(
        df.groupby(target_name)[["vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake"]]
        .agg(["min", "mean", "median", "max", "std"])
        .round(1)
        .T
    )
plot_numeric_per_disease(
    ["vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake"],
    "Mineral and B-vitamin intake distributions within each diagnosis",
)

# %%
# <Student to fill after reviewing output>
feature_8_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_8_insights', value=feature_8_insights)

# %% [markdown]
# ### C.11 Explore Feature 9: Blood and Serum Markers (`hemoglobin_levels`, `serum_vitamin_d`, `serum_vitamin_b12`, `serum_folate`)

# %%
feature_9_name = "hemoglobin_levels, serum_vitamin_d, serum_vitamin_b12, serum_folate"

plot_data_quality(
    ["hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate"],
    "Data quality: blood and serum markers",
)
with pd.option_context("display.max_columns", None, "display.width", 120):
    display(
        df.groupby(target_name)[["hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate"]]
        .agg(["min", "mean", "median", "max", "std"])
        .round(1)
        .T
    )
plot_numeric_per_disease(
    ["hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate"],
    "Blood and serum-marker distributions within each diagnosis",
)

# %%
# <Student to fill after reviewing output>
feature_9_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_9_insights', value=feature_9_insights)

# %% [markdown]
# ### C.12 Explore Feature 10: Symptoms (`symptoms_count` and binary symptom indicators)

# %%
feature_10_name = "symptoms_count and binary symptom indicators"

# symptoms_count is discrete (0–6); treat as categorical to show the exact distribution per disease
sc_summary = (
    df.groupby([target_name, "symptoms_count"])
    .size()
    .reset_index(name="count")
)
sc_summary["diagnosis_total"] = sc_summary.groupby(target_name)["count"].transform("sum")
sc_summary["share"] = sc_summary["count"] / sc_summary["diagnosis_total"]

symptoms_count_chart = (
    alt.Chart(sc_summary)
    .mark_bar()
    .encode(
        x=alt.X("symptoms_count:O", title="Number of symptoms"),
        y=alt.Y("share:Q", title="Share within diagnosis", axis=alt.Axis(format="%")),
        color=alt.Color(f"{target_name}:N", sort=diagnosis_order, legend=None),
        column=alt.Column(f"{target_name}:N", sort=diagnosis_order, title=None),
        tooltip=[
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("symptoms_count:O", title="Symptom count"),
            alt.Tooltip("count:Q", title="Count"),
            alt.Tooltip("share:Q", title="Share", format=".1%"),
        ],
    )
    .properties(width=90, height=220, title="Symptoms-count distribution within each diagnosis")
)
display(symptoms_count_chart)
plot_symptom_prevalence(binary_symptom_columns, "Symptom prevalence by diagnosis")

# %%
# <Student to fill after reviewing output>
feature_10_insights = ""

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
# <Student to fill after reviewing output>
feature_n_insights = ""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_n_insights', value=feature_n_insights)

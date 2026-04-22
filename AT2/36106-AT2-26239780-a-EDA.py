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
df_orig = df.copy() # Keep a copy of the original dataset for later use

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

# Manually map disease names to Wikipedia page title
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

# %% [markdown]
# Ask various LLMs to give us insights about which feature are correlated most strongly with the target variable and why:

# %%
import pandas as pd

# Effect-size priors for nutritional deficiency multi-class classification.
# Two LLM-derived clinical priors compared side-by-side.
#   Claude Opus 4.7 — released 16 Apr 2026, knowledge cutoff Jan 2026
#   GPT-5.4 Thinking — released 5 Mar 2026, knowledge cutoff Aug 2025

rows = [
    # (feature, claude_4_7, gpt_5_4, primary_class, rationale_with_apa_citations)
    ("age", 0.40, 0.35, "Rickets_Osteomalacia, Anemia",
     "Lifecycle effects: rickets is paediatric, osteomalacia adult, B12 malabsorption rises with age, and elderly malnutrition raises scurvy risk (Tucker, 2016)."),
    ("gender", 0.25, 0.22, "Anemia",
     "Menstruating and pregnant women have substantially elevated iron-deficiency anemia risk (Camaschella, 2015; World Health Organization, 2011)."),
    ("birth_country", 0.15, 0.16, "Context-dependent (Rickets_Osteomalacia, Night_Blindness)",
     "Proxies diet, fortification regimes, skin pigmentation and pre-migration deficiency burden; indirect and a fairness risk (World Health Organization, 2009)."),
    ("australian_state", 0.10, 0.14, "Rickets_Osteomalacia",
     "Coarse high-cardinality proxy for latitude and UV climate; largely redundant with latitude_band and sun_exposure_type."),
    ("bmi", 0.35, 0.42, "Rickets_Osteomalacia",
     "Higher BMI lowers serum 25-OH-D via volumetric dilution and adipose sequestration (Wortsman et al., 2000); very low BMI signals general malnutrition."),
    ("smoking_status", 0.45, 0.42, "Scurvy",
     "Smokers run 25-40% lower plasma vitamin C through oxidative depletion, requiring ~35 mg/day more to match non-smokers (Schectman et al., 1989; Lykkesfeldt et al., 2000)."),
    ("alcohol_consumption", 0.30, 0.24, "Anemia, Scurvy (Rickets_Osteomalacia, Night_Blindness)",
     "Heavy alcohol use impairs absorption and metabolism of folate, B12, vitamin C, vitamin D and vitamin A simultaneously (Lieber, 2003; Clugston & Blaner, 2012)."),
    ("exercise_level", 0.10, 0.24, "Healthy vs not-Healthy",
     "Weak general health proxy; no specific mechanism linking it to any single deficiency in this label set."),
    ("diet_type", 0.45, 0.40, "Anemia, Night_Blindness, Scurvy",
     "Diet pattern shapes multiple micronutrient sufficiencies: strict vegan diets risk B12; restrictive diets risk vitamins A and C (Pawlak et al., 2013)."),
    ("sun_exposure_type", 0.50, 0.39, "Rickets_Osteomalacia",
     "UVB-driven cutaneous synthesis is the dominant source of vitamin D; reduced exposure strongly predicts deficiency (Webb et al., 1988; Nowson et al., 2012)."),
    ("income_band", 0.30, 0.31, "Scurvy, Anemia, Night_Blindness",
     "Lower income tracks with food insecurity, lower diet quality and elevated micronutrient deficiency risk (Eicher-Miller et al., 2009)."),
    ("latitude_band", 0.30, 0.21, "Rickets_Osteomalacia",
     "Latitude governs UVB availability and cutaneous vitamin D synthesis; effect is moderate within Australia (Webb et al., 1988; Nowson et al., 2012)."),
    ("vitamin_a_intake", 0.88, 0.90, "Night_Blindness",
     "Inadequate dietary preformed retinol and provitamin A carotenoids is the direct etiologic driver of vitamin A deficiency (World Health Organization, 2009)."),
    ("vitamin_c_intake", 0.88, 0.88, "Scurvy",
     "Plasma ascorbate tracks intake closely; sustained intake below ~10 mg/day produces clinical scurvy (Levine et al., 1996)."),
    ("vitamin_d_intake", 0.75, 0.76, "Rickets_Osteomalacia",
     "Dietary vitamin D contributes meaningfully to status, especially when cutaneous synthesis is limited (Munns et al., 2016)."),
    ("vitamin_e_intake", 0.05, 0.08, "—",
     "Vitamin E deficiency does not correspond to any of the five target labels; minimal expected contribution (drop candidate)."),
    ("vitamin_b12_intake", 0.60, 0.63, "Anemia",
     "Strict plant-based diets without supplementation are an established risk pathway for B12 deficiency anemia (Pawlak et al., 2013)."),
    ("folate_intake", 0.55, 0.60, "Anemia",
     "Low folate intake contributes to megaloblastic anemia, although serum folate is a more proximal marker (Green & Datta Mitra, 2017)."),
    ("calcium_intake", 0.70, 0.73, "Rickets_Osteomalacia",
     "Nutritional rickets/osteomalacia arises from vitamin D deficiency and/or calcium deficiency (Munns et al., 2016)."),
    ("iron_intake", 0.72, 0.78, "Anemia",
     "Inadequate iron intake is the dominant cause of iron-deficiency anemia, the most prevalent anemia worldwide (Camaschella, 2015)."),
    ("hemoglobin_levels", 1.00, 1.00, "Anemia",
     "WHO-defined biomarker for anemia (World Health Organization, 2011); also depressed in scurvy via impaired iron absorption (Hirschmann & Raugi, 1999)."),
    ("serum_vitamin_d", 0.95, 0.95, "Rickets_Osteomalacia",
     "Standard biochemical marker for vitamin D status, the principal cause of nutritional rickets/osteomalacia (Holick, 2007; Munns et al., 2016)."),
    ("serum_vitamin_b12", 0.78, 0.70, "Anemia",
     "Principal biochemical clue for megaloblastic anemia and associated neurologic disease (Stabler, 2013; Reynolds, 2006)."),
    ("serum_folate", 0.65, 0.66, "Anemia",
     "Low serum folate produces megaloblastic anemia and helps distinguish nutritional anemias from iron-deficiency anemia (Green & Datta Mitra, 2017)."),
    ("has_night_blindness", 0.98, 0.98, "Night_Blindness",
     "Earliest and most specific symptom of vitamin A deficiency, often considered pathognomonic in nutritional contexts (Sommer, 2008)."),
    ("has_fatigue", 0.55, 0.82, "Anemia (Scurvy, Rickets_Osteomalacia)",
     "Biologically plausible across all four deficiency states but non-specific; primarily useful in combination (World Health Organization, 2011)."),
    ("has_bleeding_gums", 0.90, 0.88, "Scurvy",
     "Among the most specific clinical features of adult scurvy due to defective collagen synthesis (Hirschmann & Raugi, 1999)."),
    ("has_bone_pain", 0.82, 0.86, "Rickets_Osteomalacia (Scurvy)",
     "Diffuse bone pain is a hallmark of osteomalacia and a frequent rickets feature (Bhan et al., 2010); also occurs in scurvy (Hirschmann & Raugi, 1999)."),
    ("has_muscle_weakness", 0.72, 0.80, "Rickets_Osteomalacia",
     "Proximal myopathy is characteristic of vitamin D deficiency–related osteomalacia (Bhan et al., 2010); also occurs in scurvy."),
    ("Peripheral neuropathy", 0.50, 0.48, "Anemia (via B12)",
     "Characteristic neurological manifestation of B12 deficiency, may precede hematologic changes (Reynolds, 2006; Stabler, 2013)."),
    ("has_memory_problems", 0.30, 0.28, "Anemia (via B12)",
     "Cognitive and neuropsychiatric symptoms can accompany B12 deficiency but are non-specific to the five target labels (Reynolds, 2006)."),
    ("has_pale_skin", 0.65, 0.60, "Anemia",
     "Classical anemia sign but with poor inter-rater reliability and influenced by baseline skin tone (Camaschella, 2015)."),
    ("symptoms_count", 0.45, 0.58, "Healthy vs not-Healthy",
     "Useful aggregate discriminator between Healthy and non-Healthy but non-specific to any single deficiency."),
]

df_effect_size = pd.DataFrame(
    rows,
    columns=["feature", "claude_opus_4_7", "gpt_5_4_thinking",
             "primary_class", "rationale_with_apa_citations"],
)
df_effect_size.insert(3, "mean",     ((df_effect_size["claude_opus_4_7"] + df_effect_size["gpt_5_4_thinking"]) / 2).round(3))
df_effect_size.insert(4, "abs_diff", (df_effect_size["claude_opus_4_7"] -  df_effect_size["gpt_5_4_thinking"]).abs().round(3))

# Sort by mean effect size:
df_effect_size = df_effect_size.sort_values(by="mean", ascending=False).reset_index(drop=True)

# --- pretty Jupyter display ---
(df_effect_size.style
   .background_gradient(subset=["claude_opus_4_7", "gpt_5_4_thinking", "mean"],
                        cmap="Blues", vmin=0, vmax=1)
   .background_gradient(subset=["abs_diff"], cmap="OrRd", vmin=0, vmax=0.3)
   .format({"claude_opus_4_7": "{:.2f}", "gpt_5_4_thinking": "{:.2f}",
            "mean": "{:.2f}", "abs_diff": "{:.2f}"})
   .set_properties(subset=["rationale_with_apa_citations"],
                   **{"text-align": "left", "white-space": "normal"})
   .set_properties(subset=["primary_class"], **{"white-space": "normal"})
   .set_table_styles([{"selector": "th", "props": [("text-align", "center")]}]))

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
- Anemia is associated with Hemoglobin levels, iron and Vitamin B12 deficiency.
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
# Helper functions created with support from OpenAI Codex (GPT-5.4)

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


def multiline_n_axis():
    return alt.Axis(
        labelExpr="split(datum.label, '|')",
        labelLineHeight=11,
    )


numeric_axis_titles = {
    "age": "Age (years)",
    "bmi": "BMI (kg/m^2)",
    "vitamin_a_intake": "Vitamin A intake (% RDA)",
    "vitamin_c_intake": "Vitamin C intake (% RDA)",
    "vitamin_d_intake": "Vitamin D intake (% RDA)",
    "vitamin_e_intake": "Vitamin E intake (% RDA)",
    "vitamin_b12_intake": "Vitamin B12 intake (% RDA)",
    "folate_intake": "Folate intake (% RDA)",
    "calcium_intake": "Calcium intake (% RDA)",
    "iron_intake": "Iron intake (% RDA)",
    "hemoglobin_levels": "Hemoglobin (g/dL)",
    "serum_vitamin_d": "Serum vitamin D (ng/mL)",
    "serum_vitamin_b12": "Serum vitamin B12 (pg/mL)",
    "serum_folate": "Serum folate (ng/mL)",
}


def numeric_axis_title(feature_name):
    return numeric_axis_titles.get(feature_name, feature_name)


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
    symptom_counts = (
        df.melt(
            id_vars=[target_name],
            value_vars=symptom_features,
            var_name="symptom",
            value_name="present",
        )
        .groupby([target_name, "symptom"])["present"]
        .agg(present_count="sum", diagnosis_total="size")
        .reset_index()
    )
    symptom_rates = symptom_rates.merge(symptom_counts, on=[target_name, "symptom"])
    symptom_rates["symptom_total"] = symptom_rates.groupby("symptom")["present_count"].transform("sum")
    symptom_rates["symptom_label"] = (
        symptom_rates["symptom"].astype(str) + "|n=" +
        symptom_rates["symptom_total"].astype(int).map(lambda x: f"{x:,}")
    )
    symptom_rates["diagnosis_label"] = (
        symptom_rates[target_name].astype(str) + "|n=" +
        symptom_rates["diagnosis_total"].astype(int).map(lambda x: f"{x:,}")
    )
    diag_to_label = dict(zip(symptom_rates[target_name], symptom_rates["diagnosis_label"]))
    diagnosis_order_lbl = [diag_to_label[v] for v in diagnosis_order if v in diag_to_label]
    symptom_order_lbl = (
        symptom_rates[["symptom", "symptom_label"]]
        .drop_duplicates()["symptom_label"]
        .tolist()
    )

    display(symptom_rates.pivot(index="symptom", columns=target_name, values="present").round(3))

    chart = (
        alt.Chart(symptom_rates)
        .mark_rect()
        .encode(
            x=alt.X("diagnosis_label:N", sort=diagnosis_order_lbl,
                    title="Disease diagnosis", axis=multiline_n_axis()),
            y=alt.Y("symptom_label:N", sort=symptom_order_lbl,
                    title="Symptom", axis=multiline_n_axis()),
            color=alt.Color(
                "present:Q",
                title="Rate",
                scale=alt.Scale(scheme="oranges"),
                legend=alt.Legend(format=".0%"),
            ),
            tooltip=[
                alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
                alt.Tooltip("symptom:N", title="Symptom"),
                alt.Tooltip("present_count:Q", title="Present count", format=","),
                alt.Tooltip("symptom_total:Q", title="Symptom total", format=","),
                alt.Tooltip("diagnosis_total:Q", title="Diagnosis total", format=","),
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
            {"feature": feat, "feature_label": f"{feat}|n={n:,}", "status": "valid",    "sort_key": 0, "count": n_valid,    "total": n, "share": n_valid    / n},
            {"feature": feat, "feature_label": f"{feat}|n={n:,}", "status": "missing",  "sort_key": 1, "count": n_missing,  "total": n, "share": n_missing  / n},
            {"feature": feat, "feature_label": f"{feat}|n={n:,}", "status": "negative", "sort_key": 2, "count": n_negative, "total": n, "share": n_negative / n},
        ])

    if any_not_valid:
        quality_df = pd.DataFrame(records)
        feature_sort = [f"{feat}|n={len(df):,}" for feat in features]

        chart = (
            alt.Chart(quality_df)
            .mark_bar()
            .encode(
                y=alt.Y("feature_label:N", title=None, sort=feature_sort, axis=multiline_n_axis()),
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
                    alt.Tooltip("count:Q", title="Count", format=","),
                    alt.Tooltip("total:Q", title="Total rows", format=","),
                    alt.Tooltip("share:Q", title="Share", format=".2%"),
                ],
            )
            .properties(width=550, height=max(60, len(features) * 35), title=title)
        )
        display(chart)
    else:
        print(f"No missing or negative values found in the selected features (n={len(df):,} rows per feature).")


def plot_numeric_per_disease(features, title, bandwidth_factor=0.3):
    """
    One plot per feature. Within each plot: 5 stacked rows, one per diagnosis,
    each row showing a KDE density curve with a boxplot pinned near the bottom
    and a red dashed line at x=0. Diagnoses are color-coded consistently across
    all feature plots; rows share an x-axis so distributions can be compared.
    """
    # One colour per diagnosis, consistent across all feature plots
    _palette = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759", "#76b7b2"]
    color_map = {d: _palette[i % len(_palette)] for i, d in enumerate(diagnosis_order)}

    panel_h = 80
    panel_w = 500
    box_y   = panel_h - 12

    for feat in features:
        feat_df_all = df[[feat, target_name]].dropna(subset=[feat])

        rows = []
        for disease in diagnosis_order:
            color   = color_map[disease]
            cell_df = (
                feat_df_all[feat_df_all[target_name] == disease]
                .rename(columns={feat: "value"})
            )
            n = len(cell_df)

            vals = cell_df["value"]
            scott_bw = 1.06 * vals.std() * len(vals) ** (-0.2)
            bw = float(scott_bw * bandwidth_factor)

            density = (
                alt.Chart(cell_df)
                .transform_density("value", as_=["value", "density"], bandwidth=bw)
                .mark_area(opacity=0.5, color=color,
                           line={"color": color, "strokeWidth": 1.5})
                .encode(
                    x=alt.X("value:Q", title=numeric_axis_title(feat)),
                    y=alt.Y("density:Q", axis=None),
                )
            )

            box = (
                alt.Chart(cell_df)
                .mark_boxplot(extent=1.5, size=12, color=color)
                .encode(
                    x=alt.X("value:Q"),
                    y=alt.value(box_y),
                )
            )

            zero_line = (
                alt.Chart(pd.DataFrame({"x": [0]}))
                .mark_rule(color="red", strokeDash=[4, 2], size=1.5)
                .encode(x="x:Q")
            )

            row_chart = alt.layer(density, zero_line, box).properties(
                width=panel_w,
                height=panel_h,
                title=alt.TitleParams(
                    text=f"{disease}  (n={n:,})",
                    anchor="start", fontSize=11, color=color,
                ),
            )
            rows.append(row_chart)

        feat_chart = (
            alt.vconcat(*rows)
            .resolve_scale(x="shared")   # align all 5 disease panels on the same x-axis
            .properties(title=alt.TitleParams(text=feat, anchor="start", fontSize=13))
        )
        display(feat_chart)


def plot_categorical_heatmap(feature_name, title, sort_order=None, top_n=None):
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

    # NEW: column totals (across diagnoses) for the x-axis labels
    summary["feature_total"] = summary.groupby(feature_name)["count"].transform("sum")

    # NEW: build "Value|n=1,234" labels — the pipe is the line-break delimiter
    summary["feature_label"] = (
        summary[feature_name].astype(str) + "|n=" +
        summary["feature_total"].astype(int).map(lambda x: f"{x:,}")
    )
    summary["diagnosis_label"] = (
        summary[target_name].astype(str) + "|n=" +
        summary["diagnosis_total"].astype(int).map(lambda x: f"{x:,}")
    )

    if sort_order is None:
        sort_order = (
            summary.groupby(feature_name)["count"]
            .sum()
            .sort_values(ascending=False)
            .index.tolist()
        )

    # NEW: map the existing sort orders onto the labelled values
    feat_to_label = dict(zip(summary[feature_name], summary["feature_label"]))
    diag_to_label = dict(zip(summary[target_name], summary["diagnosis_label"]))
    sort_order_lbl       = [feat_to_label[v] for v in sort_order      if v in feat_to_label]
    diagnosis_order_lbl  = [diag_to_label[v] for v in diagnosis_order if v in diag_to_label]

    # NEW: split('|') turns "Heavy|n=4,521" into a 2-line tick label
    multiline_axis = alt.Axis(
        labelExpr="split(datum.label, '|')",
        labelLineHeight=11,
    )

    xy = dict(
        x=alt.X("feature_label:N", sort=sort_order_lbl,
                title=feature_name, axis=multiline_axis),
        y=alt.Y("diagnosis_label:N", sort=diagnosis_order_lbl,
                title="Diagnosis", axis=multiline_axis),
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
            alt.Tooltip("count:Q", title="Count", format=","),
            alt.Tooltip("feature_total:Q", title=f"{feature_name} total", format=","),
            alt.Tooltip("diagnosis_total:Q", title="Diagnosis total", format=","),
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
        width=max(60 * len(sort_order_lbl), 220),   # a touch wider for the n= line
        height=180,                                  # a touch taller for the n= line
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
    counts["diagnosis_total"] = counts.groupby(target_name)["count"].transform("sum")
    counts["share"] = counts["count"] / counts["cat_total"]

    # Overall disease prevalence computed on the full dataset (not filtered by top_n)
    prev = df[target_name].value_counts(normalize=True)
    overall = pd.DataFrame({target_name: prev.index, "avg_prevalence": prev.values})

    summary = counts.merge(overall, on=target_name)
    summary["deviation"] = summary["share"] - summary["avg_prevalence"]
    summary["feature_label"] = (
        summary[feature_name].astype(str) + "|n=" +
        summary["cat_total"].astype(int).map(lambda x: f"{x:,}")
    )
    summary["diagnosis_label"] = (
        summary[target_name].astype(str) + "|n=" +
        summary["diagnosis_total"].astype(int).map(lambda x: f"{x:,}")
    )

    sort_order = (
        combined.groupby(feature_name).size()
        .sort_values(ascending=False)
        .index.tolist()
    )
    feat_to_label = dict(zip(summary[feature_name], summary["feature_label"]))
    diag_to_label = dict(zip(summary[target_name], summary["diagnosis_label"]))
    sort_order_lbl = [feat_to_label[v] for v in sort_order if v in feat_to_label]
    diagnosis_order_lbl = [diag_to_label[v] for v in diagnosis_order if v in diag_to_label]

    multiline_axis = alt.Axis(
        labelExpr="split(datum.label, '|')",
        labelLineHeight=11,
    )

    max_abs = float(summary["deviation"].abs().max())
    threshold = max_abs * 0.5  # cells beyond this get white text

    xy = dict(
        x=alt.X("feature_label:N", sort=sort_order_lbl,
                title=feature_name, axis=multiline_axis),
        y=alt.Y("diagnosis_label:N", sort=diagnosis_order_lbl,
                title="Diagnosis", axis=multiline_axis),
    )
    base = alt.Chart(summary)

    rect = base.mark_rect().encode(
        **xy,
        color=alt.Color(
            "deviation:Q",
            title="Deviation\nfrom average",
            scale=alt.Scale(scheme="redblue", domainMid=0,
                            domain=[-max_abs, max_abs]),
            legend=alt.Legend(format="+.0%"),
        ),
        tooltip=[
            alt.Tooltip(f"{feature_name}:N", title=feature_name),
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("count:Q", title="Count", format=","),
            alt.Tooltip("cat_total:Q", title="Category total", format=","),
            alt.Tooltip("diagnosis_total:Q", title="Diagnosis total", format=","),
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
        width=max(60 * len(sort_order_lbl), 220),
        height=180,
        title=title + ("" if top_n is None else f"  (top {top_n} shown)"),
    )
    display(chart)


# %% [markdown]
# ### C.3 Explore Feature 1: Identifier Columns (`customer_id`, `patient_id`, `phone`)
#
# First we have to explore the identifier columns. In particular, we must check if we have duplicate data, because during the global interpretation we say 5800 patient_ids and rows, but only 5000 unique customer_ids. Are these patients with multiple measurements or duplicates? Full_name, emails and phone numbers point to only around 3,900 to 4,000 different people.

# %%
feature_1_name = "customer_id, patient_id, phone, other PII"
df = df_orig.copy()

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

df = df_clean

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
sc_summary["symptoms_count_total"] = sc_summary.groupby("symptoms_count")["count"].transform("sum")
sc_summary["symptoms_count_label"] = (
    sc_summary["symptoms_count"].astype(str) + "|n=" +
    sc_summary["symptoms_count_total"].astype(int).map(lambda x: f"{x:,}")
)
sc_summary["diagnosis_label"] = (
    sc_summary[target_name].astype(str) + "|n=" +
    sc_summary["diagnosis_total"].astype(int).map(lambda x: f"{x:,}")
)
symptoms_count_order = (
    sc_summary[["symptoms_count", "symptoms_count_label"]]
    .drop_duplicates()
    .sort_values("symptoms_count")["symptoms_count_label"]
    .tolist()
)
diag_to_label = dict(zip(sc_summary[target_name], sc_summary["diagnosis_label"]))
diagnosis_order_lbl = [diag_to_label[v] for v in diagnosis_order if v in diag_to_label]

symptoms_count_chart = (
    alt.Chart(sc_summary)
    .mark_bar()
    .encode(
        x=alt.X("symptoms_count_label:O", sort=symptoms_count_order,
                title="Number of symptoms", axis=multiline_n_axis()),
        y=alt.Y("share:Q", title="Share within diagnosis", axis=alt.Axis(format="%")),
        color=alt.Color(f"{target_name}:N", sort=diagnosis_order, legend=None),
        column=alt.Column("diagnosis_label:N", sort=diagnosis_order_lbl,
                          title=None, header=alt.Header(labelExpr="split(datum.label, '|')")),
        tooltip=[
            alt.Tooltip(f"{target_name}:N", title="Diagnosis"),
            alt.Tooltip("symptoms_count:O", title="Symptom count"),
            alt.Tooltip("count:Q", title="Count", format=","),
            alt.Tooltip("symptoms_count_total:Q", title="Symptom-count total", format=","),
            alt.Tooltip("diagnosis_total:Q", title="Diagnosis total", format=","),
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

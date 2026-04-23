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
# # **Preparation Notebook**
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
    assignment="AT2",
)
# On Google Colab at.run() works, locally it doesn't:
import sys
if 'google.colab' in sys.modules:
    at.run()
else:
    at.folder_path = Path.cwd() / at.folder_dir

# %% [markdown]
# ---
# ## Student Information

# %%
# Identify this submission for marking.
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
# No additional packages used

# %% [markdown]
# ### 0.b Import Packages

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %%
# Seed random number generators so preparation splits are reproducible.
import random
import numpy as np
from IPython.display import display

random.seed(42)
np.random.seed(42)



# %% [markdown]
# ---
# ## A. Feature Selection
#

# %% [markdown]
# ## A.0 # Load Data

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
try:
  df = pd.read_csv(at.folder_path / "disease.csv")
except Exception as e:
  print(e)

# %%
# disease_diagnosis is the label column that later notebooks predict.
target_name = "disease_diagnosis"



# %% [markdown]
# ### A.1 Approach 1 - Domain-based categorisation and PII exclusion
#
# Based on the EDA, I categorised the columns into groups by role and predictive usefulness. Personal identifiers
# (customer_id, patient_id, full_name, address, email, phone, ...) have no predictive value, could let the model
# memorise individuals, and raise privacy concerns - so they are excluded.

# %%
# Pure identifiers / PII - dropped from modelling
personal_info_columns = [
    "customer_id", "patient_id", "full_name",
    "address", "address_number", "street_name", "street_suffix",
    "postcode", "city", "email", "phone",
]

# Clinical symptoms (binary 0/1 + aggregated count)
symptom_columns = [
    "has_night_blindness", "has_fatigue", "has_bleeding_gums", "has_bone_pain",
    "has_muscle_weakness", "Peripheral neuropathy", "has_memory_problems", "has_pale_skin",
    "symptoms_count",
]

# Continuous numerical features
numeric_feature_candidates = [
    "age", "bmi",
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]

# Categorical features (unordered + ordinal)
categorical_feature_candidates = [
    "gender", "birth_country",
    "smoking_status", "alcohol_consumption", "exercise_level", "diet_type",
    "sun_exposure_type", "income_band", "latitude_band",
    "state",
]

# %%
# My first feature selection insight is:
feature_selection_1_insights = """
My first approach groups dataset columns by role:
  (1) Personal identifiers / PII - customer_id, patient_id, full_name, address, address_number, street_name,
      street_suffix, postcode, city, email, phone. Excluded: no predictive signal, risk of memorisation and
      privacy/fairness concerns.
  (2) Continuous clinical / nutritional features - age, bmi, eight dietary intakes, four serum biomarkers.
  (3) Categorical lifestyle / exposure features - gender, birth_country, smoking_status, alcohol_consumption,
      exercise_level, diet_type, sun_exposure_type, income_band, latitude_band, state.
  (4) Symptom indicators - eight binary flags plus symptoms_count.

The PII group is excluded entirely. The rest is taken forward into approach 2 for EDA-driven pruning.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_1_insights', value=feature_selection_1_insights)

# %% [markdown]
# ### A.2 Approach 2 - EDA-driven pruning of synthetic / uninformative features
#
# During EDA I found that a handful of categorical columns behave like synthetic noise - they have no signal
# against the target and, in the case of `state` vs `latitude_band`, are internally inconsistent (a sanity
# cross-check showed latitude_band is not correlated with the Australian state the patient lives in, so neither
# one carries real geographic information). These are dropped here so they don't add noise to the model.

# %%
# Dropped after EDA:
#   state          - deviations are +/-2% across all classes (uniform by diagnosis)
#                    AND latitude_band is inconsistent with state, so state carries no real geographic info.
#   latitude_band  - flat across all classes, synthetic noise.
#
# Kept despite weak standalone signal:
#   gender         - 50/50 marginal split, no shift in class priors, BUT kept for potential interaction with
#                    biomarkers (sex-specific clinical cut-offs for anemia, osteomalacia, etc.).
#   bmi            - distributions almost identical across classes, artificially bounded [15, 45].
#                    Kept for possible interactions (e.g. with serum_vitamin_d).
#   vitamin_e_intake - no target disease corresponds to vitamin E; kept because it feeds the aggregate
#                    total_nutrient_intake engineered feature and is cheap to keep.
#
# Raw birth_country is replaced by an engineered 'is_australian' flag in section C, so the original
# high-cardinality column is dropped from the final feature list.

categorical_drop_after_eda = ["state", "latitude_band"]

# %%
# My second feature selection insight is:
feature_selection_2_insights = """
During EDA several features showed no usable signal:
  - `state`: disease-class deviations are +/- 2% across all 8 states/territories - essentially uniform.
    A sanity cross-check showed `latitude_band` is NOT correlated with `state`, confirming both are
    synthetic noise with no real geographic meaning. Both are dropped.
  - `postcode`: 5,000 near-unique numeric values - too high-cardinality, not enough rows per postcode to
    aggregate reliably. Dropped.
  - `birth_country`: 75% of patients are Australian and most non-AU countries have n<100, so per-country
    effects are statistically fragile and risk overfitting on nationality. Replaced with an engineered
    binary `is_australian` feature in section C.

Features kept despite weak standalone signal (potential interaction value):
  - `gender`: balanced across diagnoses, but kept for sex-specific biomarker cut-offs (e.g. hemoglobin).
  - `bmi`: distributions near-identical across diagnoses but the continuous value may help in interactions.
  - `vitamin_e_intake`: no corresponding deficiency class, but contributes to the aggregate total intake.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_2_insights', value=feature_selection_2_insights)

# %% [markdown]
# ### A.n Approach "Biomarkers, intakes and symptoms as primary predictors"
#
# The strongest signals found during EDA are the clinical features that directly encode each disease
# mechanism. All are kept.

# %%
# My feature selection insight is:
feature_selection_n_insights = """
The EDA identified the causal / biomedical drivers for each disease and these are the features I expect to
carry the most predictive power:
  - `vitamin_a_intake`  -> Night_Blindness  (median intake 38 vs Healthy 104)
  - `vitamin_c_intake`  -> Scurvy           (median intake 28 vs Healthy 103)
  - `vitamin_d_intake`  -> Rickets_Osteomalacia (median 33 vs Healthy 92)
  - `serum_vitamin_d`   -> Rickets_Osteomalacia (only serum marker that behaves clinically here)
  - `sun_exposure_type` -> Rickets_Osteomalacia (Low = 67% of Rickets cases)
  - `income_band`       -> All deficiency classes (monotonic with class risk)
  - `diet_type`         -> Anemia (vegan 36%) and Rickets_Osteomalacia (vegan 44%)
  - `symptoms_count` + binary symptoms -> each disease has a distinct symptom profile

Features I expect low/zero importance from but kept anyway for completeness:
  - `hemoglobin_levels`, `serum_vitamin_b12`, `serum_folate` - showed anomalous distributions during EDA
    (hemoglobin levels for anemia do not reflect the clinical cut-off; B12 was near-identical between
    anemia and rickets). Likely synthetic-data issues. Kept because they might still help a tree model.
  - `age`, `gender`, `bmi` - weak marginals, potential interaction value.
  - `vitamin_e_intake` - no associated disease, contributes to the aggregate.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_n_insights', value=feature_selection_n_insights)

# %% [markdown]
# ### A.z Final Selection of Features

# %%
# Final list: all candidates minus the EDA-dropped columns.
# (birth_country is kept here; it is collapsed into the engineered 'is_australian' flag in section C.)
features_list_numeric = numeric_feature_candidates.copy()
features_list_categorical = [c for c in categorical_feature_candidates if c not in categorical_drop_after_eda]
features_list_symptoms = symptom_columns.copy()

features_list = features_list_numeric + features_list_categorical + features_list_symptoms

print(f"Selected {len(features_list)} features (raw, before engineering):")
for i, f in enumerate(features_list):
    if f in features_list_numeric:     kind = "numerical"
    elif f in features_list_categorical: kind = "categorical"
    else:                                kind = "symptom"
    print(f" {i+1:>2}. {f:<25} ({kind})")

# %%
# My feature selection explanation is:
feature_selection_explanations = """
Final feature set: all biomarkers, intakes, symptom indicators, plus the lifestyle / exposure categoricals
that showed signal (sun_exposure_type, income_band, diet_type, smoking_status, alcohol_consumption,
exercise_level) and gender. All PII, state, latitude_band and postcode are excluded. birth_country is retained
temporarily so the feature-engineering step can collapse it to is_australian.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown]
# ---
# ## B. Data Cleaning

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets
try:
  df_clean = df.copy()  # B.1 works on the full frame (deduplication), then we project to features_list
except Exception as e:
  print(e)

# %% [markdown]
# ### B.1 Fixing "Duplicate rows hidden behind unique patient_id"
#
# During EDA I found that although `patient_id` is unique for every row, dropping `patient_id` reveals
# ~800 fully-duplicated records (same PII, same clinical values). Deduplicating before splitting prevents
# the same patient appearing in both train and test.

# %%
dedupe_cols = [c for c in df_clean.columns if c != "patient_id"]
n_before = len(df_clean)
df_clean = df_clean.drop_duplicates(subset=dedupe_cols, keep="first").reset_index(drop=True)
n_after = len(df_clean)
print(f"Removed {n_before - n_after} duplicate rows (patient_id ignored). Remaining: {n_after}")

# Now project down to the features we will model + target
df_clean = df_clean[features_list + [target_name]].copy()

# %%
# My first data cleaning explanation is:
data_cleaning_1_explanations = """
Issue: patient_id is unique for every row, but ~800 rows are otherwise identical duplicates (same PII, same
clinical values, different patient_id). Left in, these bias training toward the repeated profiles AND leak the
same patient between the train / validation / test splits, inflating validation performance.

Fix: drop duplicates on all columns except patient_id BEFORE any split. 5,800 -> 5,000 rows.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_1_explanations', value=data_cleaning_1_explanations)

# %% [markdown]
# ### B.2 Fixing "Two different kinds of missingness in categorical columns"
#
# The raw CSV encodes missingness two distinct ways in every categorical column:
# (1) blank / NaN cells and (2) a literal `"Unknown"` string. Counts differ substantially - e.g.
# `alcohol_consumption` has 1,952 NaNs vs only 51 raw `"Unknown"`. Collapsing them loses information.
# I map NaN to a new `"Missing"` level, leaving any raw `"Unknown"` values untouched, so the model can learn
# separate effects if the two behave differently.

# %%
for col in features_list_categorical:
    n_na = df_clean[col].isna().sum()
    if n_na > 0:
        print(f"  {col:<25} filling {n_na} NaNs with 'Missing' (distinct from raw 'Unknown')")
    df_clean[col] = df_clean[col].fillna("Missing").astype(str)

# Sanity check: no more NaNs in categorical columns; 'Missing' and 'Unknown' are separate levels
assert df_clean[features_list_categorical].isna().sum().sum() == 0

# %%
# My second data cleaning explanation is:
data_cleaning_2_explanations = """
Issue: every categorical column has missingness encoded two ways in the raw data:
 (1) blank NaN cells and (2) a literal 'Unknown' string. They have different counts (e.g. alcohol_consumption
 1,952 NaN vs 51 'Unknown'), so collapsing them discards information. Dropping NaN rows is not viable either -
 alcohol_consumption is ~34% blank and the rare classes (Night_Blindness, Scurvy) have 60-80% more missing
 values per patient than the majority classes, so missingness itself carries signal.

Fix: map every NaN to a new 'Missing' level, leave 'Unknown' as-is. The model can then learn separate effects.

Row-level missingness check during EDA showed missing values are NOT clustered in a small set of broken
patients (mean 0.53 NaN/row, max 5) - so no need to drop any rows for too-many-missing.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_2_explanations', value=data_cleaning_2_explanations)

# %% [markdown]
# ### B.3 Fixing "Negative numeric values in intakes and serum markers"
#
# EDA revealed that several numeric columns contain negative values - a synthetic-data artefact from Gaussian
# noise around a low mean. Intakes and serum concentrations cannot physically be negative. I clip to 0.

# %%
# Clip impossible negative medical values before modelling.
clip_to_nonneg_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
    "hemoglobin_levels", "serum_vitamin_d", "serum_vitamin_b12", "serum_folate",
]
for col in clip_to_nonneg_cols:
    n_neg = (df_clean[col] < 0).sum()
    if n_neg > 0:
        print(f"  {col:<25} clipping {n_neg} negative values to 0")
        df_clean[col] = df_clean[col].clip(lower=0)



# %%
# My third data cleaning explanation is:
data_cleaning_3_explanations = """
Issue: intakes (vitamin A/C/D/E, B12, folate, calcium, iron) and serum markers (hemoglobin, vitamin D, B12,
folate) have small numbers of negative values - a data-generation artefact (Gaussian noise around a low mean)
that is physically impossible.

Fix: clip these columns to a minimum of 0. Affects only a handful of rows per column and restores physical
plausibility without losing data.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_3_explanations', value=data_cleaning_3_explanations)

# %% [markdown]
# ### B.4 Fixing "Target variable completeness"

# %%
# disease_diagnosis is the label column that later notebooks predict.
n_missing_target = df_clean[target_name].isna().sum()
print(f"Missing values in target '{target_name}': {n_missing_target}")
if n_missing_target > 0:
    df_clean = df_clean.dropna(subset=[target_name]).reset_index(drop=True)
    print(f"After dropping, remaining rows: {len(df_clean)}")



# %%
# My final data cleaning explanation is:
data_cleaning_n_explanations = """
Without a target label a row is not usable for supervised learning. In this dataset the target is fully
labelled, so this is preventive and a no-op; left in for robustness.
"""


# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_n_explanations', value=data_cleaning_n_explanations)

# %% [markdown]
# ---
# ## C. Feature Engineering

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets
try:
  df_eng = df_clean.copy()
except Exception as e:
  print(e)

# %% [markdown]
# ### C.1 New Feature "is_australian"
#
# 75% of patients were born in Australia and most non-AU countries have n<100, so per-country effects are
# statistically fragile. Several major immigration countries (e.g. China) are missing entirely from the data.
# I collapse birth_country to a binary AU / non-AU flag: this retains the coarse signal, reduces cardinality
# and overfitting risk, and avoids predicting on individual nationalities (fairness concern).

# %%
df_eng["is_australian"] = (df_eng["birth_country"] == "AU").astype(str)
df_eng = df_eng.drop(columns=["birth_country"])

# Swap birth_country for is_australian in the feature lists
features_list_categorical = [c if c != "birth_country" else "is_australian" for c in features_list_categorical]
features_list             = [c if c != "birth_country" else "is_australian" for c in features_list]

print(df_eng["is_australian"].value_counts())

# %%
# My feature engineering explanation is:
feature_engineering_1_explanations = """
is_australian replaces birth_country. The raw column has 13 levels dominated by AU (75%), with most non-AU
countries at n<100 - too small to learn stable per-country effects. Important immigration countries are
missing entirely. The binary flag captures the coarse AU/non-AU signal visible in the EDA (Night_Blindness
was noticeably under-represented in AU-born patients) while reducing cardinality, overfitting risk and
fairness exposure.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown]
# ---
# ## D. Data Preparation for Modeling

# %% [markdown]
# ### D.1 Split Datasets
#
# The dataset arrives as a single CSV, so I split it myself. The target is imbalanced (Night_Blindness ~4.6%,
# Scurvy ~3.0%), so I stratify on the target to preserve class proportions in each split. Split: 70 / 15 / 15,
# random_state=42. Deduplication happened in B.1 so no patient leaks between splits.

# %%
# Check class balance so rare-disease results are interpreted against support counts.
from sklearn.model_selection import train_test_split

X_all = df_eng.drop(columns=[target_name])
y_all = df_eng[target_name]

X_trainval, X_test, y_trainval, y_test = train_test_split(
    X_all, y_all,
    test_size=0.15, random_state=42, stratify=y_all,
)
X_train, X_val, y_train, y_val = train_test_split(
    X_trainval, y_trainval,
    test_size=0.15 / 0.85, random_state=42, stratify=y_trainval,
)

print("Split sizes:")
print(f"  Train: {len(X_train):>5}  ({len(X_train)/len(X_all):.1%})")
print(f"  Val:   {len(X_val):>5}  ({len(X_val)/len(X_all):.1%})")
print(f"  Test:  {len(X_test):>5}  ({len(X_test)/len(X_all):.1%})")

print("\nClass distribution per split:")
dist = pd.concat(
    [y_train.value_counts(normalize=True).rename("train"),
     y_val.value_counts(normalize=True).rename("val"),
     y_test.value_counts(normalize=True).rename("test")],
    axis=1,
).round(3)
display(dist)



# %%
# My data splitting explanation is:
data_splitting_explanations = """
Single-CSV dataset, so I split it myself. Because the target is imbalanced (Night_Blindness ~4.6%,
Scurvy ~3.0%) a random split could produce validation/test sets that under-represent or miss the rare
classes entirely. Stratified split on the target preserves the class proportions in all three sets.
Ratios: 70% train, 15% validation, 15% test, random_state=42 for reproducibility. Deduplication in B.1
ensures no patient leaks across the splits.
"""


# %%
# Do not modify this code
print_tile(size="h3", key='data_splitting_explanations', value=data_splitting_explanations)

# %% [markdown]
# ### D.2 Data Transformation One-Hot Encoding of categorical features

# %%
X_train = pd.get_dummies(X_train, columns=features_list_categorical)
X_val   = pd.get_dummies(X_val,   columns=features_list_categorical)
X_test  = pd.get_dummies(X_test,  columns=features_list_categorical)

# Align val/test columns to train (fill missing levels with 0) so all three matrices share a layout.
X_val  = X_val.reindex(columns=X_train.columns, fill_value=0)
X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

print(f"Feature matrix after one-hot encoding: {X_train.shape[1]} columns")

# %%
# My first data transformation explanation is:
data_transformation_1_explanations = """
Regression/classification models cannot accept categorical strings directly. One-hot encoding turns each level
into its own 0/1 column without implying a spurious order between categories. I fit the set of columns on the
training split and reindex validation/test against it (missing levels -> 0) so the three matrices have an
identical column layout even if a rare level is absent from one of the splits.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_1_explanations', value=data_transformation_1_explanations)

# %% [markdown]
# ### D.3 Data Transformation Standard scaling of numerical features

# %%
from sklearn.preprocessing import StandardScaler

numeric_cols_to_scale = features_list_numeric  # includes engineered total_nutrient_intake

scaler = StandardScaler()
X_train[numeric_cols_to_scale] = scaler.fit_transform(X_train[numeric_cols_to_scale])
X_val[numeric_cols_to_scale]   = scaler.transform(X_val[numeric_cols_to_scale])
X_test[numeric_cols_to_scale]  = scaler.transform(X_test[numeric_cols_to_scale])

# %%
# My second data transformation explanation is:
data_transformation_2_explanations = """
Numeric features span very different native scales (age 0-100, intakes in the hundreds, serum markers in the
tens). Distance- and gradient-based models (logistic regression, SVM, KNN, neural networks) will otherwise be
dominated by the largest-scale feature. StandardScaler centres each feature to mean 0 and unit variance. Fit
on train only and apply to validation/test to avoid leaking their statistics into training.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_2_explanations', value=data_transformation_2_explanations)

# %% [markdown]
# ### D.4 Data Transformation Encoding of the target variable

# %%
# disease_diagnosis is the label column that later notebooks predict.
from sklearn.preprocessing import LabelEncoder

target_encoder = LabelEncoder()
y_train = pd.Series(target_encoder.fit_transform(y_train), index=y_train.index, name=target_name)
y_val   = pd.Series(target_encoder.transform(y_val),       index=y_val.index,   name=target_name)
y_test  = pd.Series(target_encoder.transform(y_test),      index=y_test.index,  name=target_name)

print("Target class encoding:")
for i, cls in enumerate(target_encoder.classes_):
    print(f"  {i} -> {cls}")



# %%
# My third data transformation explanation is:
data_transformation_3_explanations = """
The target disease_diagnosis is a string with five classes. Most scikit-learn and gradient-boosting
classifiers work most cleanly with an integer-encoded target. LabelEncoder (fit on the training split only)
gives a stable mapping I can invert for reporting. The class-name mapping is printed so results can be
translated back to the original labels.
"""



# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_3_explanations', value=data_transformation_3_explanations)

# %% [markdown]
# ---
# ## E. Save Datasets
#
# > Do not change this code

# %%
# DO NOT MODIFY THE CODE IN THIS CELL

try:
  X_train.to_csv(at.folder_path / 'X_train.csv', index=False)
  y_train.to_csv(at.folder_path / 'y_train.csv', index=False)

  X_val.to_csv(at.folder_path / 'X_val.csv', index=False)
  y_val.to_csv(at.folder_path / 'y_val.csv', index=False)

  X_test.to_csv(at.folder_path / 'X_test.csv', index=False)
  y_test.to_csv(at.folder_path / 'y_test.csv', index=False)
except Exception as e:
  print(e)

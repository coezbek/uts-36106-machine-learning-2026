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
target_name = "disease_diagnosis"

# %% [markdown]
# ### A.1 Approach 1 - Domain-based categorisation and PII exclusion
#
# Based on the EDA, I categorised the columns into buckets based on their role and predictive usefulness.
# Personal identifiers (customer_id, patient_id, full_name, address, ...) have no predictive value and
# raise privacy/ethics concerns, so they are excluded from the feature set.

# %%
# Columns I consider pure identifiers / PII and will drop from modelling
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

# Clinical symptoms (binary 0/1 + aggregated count)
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

# Continuous numerical features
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

# Categorical features (unordered + ordinal)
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

# %%
feature_selection_1_insights = """
My first approach is based on domain knowledge. I grouped the dataset columns into four buckets based on their
role: (1) personal identifiers / PII (customer_id, patient_id, full_name, address, postcode, city, state, email,
phone), (2) continuous clinical / nutritional features (age, bmi, intakes, serum markers, hemoglobin), (3)
lifestyle and exposure categorical features (gender, birth_country, smoking_status, alcohol_consumption,
exercise_level, diet_type, sun_exposure_type, income_band, latitude_band), and (4) symptoms (binary indicators
plus the symptoms_count aggregate).

The PII bucket is excluded entirely: it has no causal link to nutritional deficiency and keeping it would risk
the model memorising individuals and introduce privacy / fairness concerns.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_1_insights', value=feature_selection_1_insights)

# %% [markdown]
# ### A.2 Approach 2 - Biomarkers and intakes as strong predictors
#
# From EDA (and supported by literature / LLM priors in the EDA notebook), the serum biomarkers and nutritional
# intakes directly correspond to the disease labels: serum vitamin D → rickets/osteomalacia, hemoglobin / iron /
# B12 → anemia, vitamin C intake → scurvy, vitamin A intake → night blindness. I therefore keep all clinical
# numerical features.

# %%
features_list_numeric = numeric_feature_candidates.copy()
features_list_categorical = categorical_feature_candidates.copy()
features_list_symptoms = symptom_columns.copy()

# %%
feature_selection_2_insights = """
The second approach is driven by the EDA findings and biomedical knowledge:
  - Serum markers (serum_vitamin_d, serum_vitamin_b12, serum_folate, hemoglobin_levels) are the most direct
    indicators of the respective deficiency diseases.
  - Dietary intakes (vitamin A/C/D/B12, folate, calcium, iron) drive the biomarker levels and are therefore
    also strongly predictive.
  - Symptom indicators (has_night_blindness, has_bleeding_gums, has_bone_pain, etc.) are highly specific
    clinical signs of the diseases and should be retained.

All these features showed clear separation across diagnoses in the EDA plots, so I keep them all.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_2_insights', value=feature_selection_2_insights)

# %% [markdown]
# ### A.n Approach "Lifestyle / exposure as supporting predictors"
#
# Lifestyle and exposure features (smoking, alcohol, exercise, diet, sun exposure, income, latitude) do not
# directly diagnose a disease but shift deficiency risk and showed visible differences across diagnoses in the
# EDA heatmaps. I keep them to help the model refine its predictions.

# %%
feature_selection_n_insights = """
Lifestyle and exposure features were less discriminative on their own than the biomarkers, but the EDA showed
meaningful shifts per diagnosis (e.g. sun_exposure_type for rickets/osteomalacia, diet_type for vegan-associated
B12 anemia, smoking_status for scurvy). I keep them as supporting features.

I intentionally drop all PII / location columns (customer_id, patient_id, full_name, address, postcode, city,
state, email, phone): they are synthetic in this dataset, carry no real clinical signal, and pose privacy risk.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_n_insights', value=feature_selection_n_insights)

# %% [markdown]
# ### A.z Final Selection of Features

# %%
features_list = (
    features_list_numeric
    + features_list_categorical
    + features_list_symptoms
)

print(f"Selected {len(features_list)} features:")
for i, f in enumerate(features_list):
    if f in features_list_numeric:
        kind = "numerical"
    elif f in features_list_categorical:
        kind = "categorical"
    else:
        kind = "symptom"
    print(f" {i+1:>2}. {f:<25} ({kind})")

# %%
feature_selection_explanations = """
Final feature set: all clinical biomarkers and intakes, all lifestyle/exposure categoricals, and all symptom
indicators - plus the target disease_diagnosis. Personal identifiers and location columns are excluded as they
carry no predictive signal and raise privacy concerns.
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
  df_clean = df[features_list + [target_name]].copy()
except Exception as e:
  print(e)

# %% [markdown]
# ### B.1 Fixing "Duplicate rows hidden behind unique patient_id"
#
# During EDA I found that although `patient_id` is unique for all 5,800 rows, dropping `patient_id` reveals
# roughly 800 fully-duplicated records (same PII, same clinical values). Keeping them would bias training and
# leak identical records between train / validation / test splits. I deduplicate on all non-identifier columns
# from the original dataset before feature selection is applied.

# %%
# Recover the original df, deduplicate on everything except patient_id (the row identifier injected
# by the data generator), then re-select the modelling features.
dedupe_cols = [c for c in df.columns if c != "patient_id"]
n_before = len(df)
df_dedup = df.drop_duplicates(subset=dedupe_cols, keep="first").reset_index(drop=True)
n_after = len(df_dedup)
print(f"Removed {n_before - n_after} duplicate rows (patient_id ignored). Remaining: {n_after}")

df_clean = df_dedup[features_list + [target_name]].copy()

# %%
data_cleaning_1_explanations = """
Issue: patient_id is unique for every row, but ~800 rows are otherwise identical duplicates (same PII, same
clinical values, different patient_id). Left in, these duplicates bias the model toward the repeated profiles
and, worse, leak the same record between train / validation / test splits, inflating validation performance.

Fix: drop duplicates on all columns except patient_id before any split. This restores one row per unique
patient profile.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_1_explanations', value=data_cleaning_1_explanations)

# %% [markdown]
# ### B.2 Fixing "Missing values in categorical columns"
#
# Several categorical columns have missing values (e.g. `smoking_status`, `alcohol_consumption`,
# `exercise_level`, `diet_type`, `sun_exposure_type`, `income_band`, `latitude_band`). Missingness itself may
# carry signal (e.g. patients with unknown lifestyle often pattern differently) and dropping rows would throw
# away a non-trivial share of the data. I map all NA values in categorical columns to an explicit "Unknown"
# category so they are preserved and modelled.

# %%
for col in features_list_categorical:
    n_na = df_clean[col].isna().sum()
    if n_na > 0:
        print(f"  {col:<25} filling {n_na} missing values with 'Unknown'")
    df_clean[col] = df_clean[col].fillna("Unknown").astype(str)

# Sanity check: no more NaNs in categorical columns
assert df_clean[features_list_categorical].isna().sum().sum() == 0

# %%
data_cleaning_2_explanations = """
Issue: several categorical columns (smoking_status, alcohol_consumption, exercise_level, diet_type,
sun_exposure_type, income_band, latitude_band) contain missing values. Dropping those rows would lose a
meaningful share of the data, and imputing with the mode would fabricate lifestyle information.

Fix: map every NA in a categorical column to an explicit 'Unknown' level. This keeps every row, preserves the
missingness signal, and lets the model learn whether 'Unknown' correlates with any diagnosis in its own right.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_2_explanations', value=data_cleaning_2_explanations)

# %% [markdown]
# ### B.3 Fixing "Target variable completeness"

# %%
n_missing_target = df_clean[target_name].isna().sum()
print(f"Missing values in target '{target_name}': {n_missing_target}")

if n_missing_target > 0:
    df_clean = df_clean.dropna(subset=[target_name]).reset_index(drop=True)
    print(f"After dropping, remaining rows: {len(df_clean)}")

# %%
data_cleaning_3_explanations = """
Without a target value we cannot learn from a row, so any row with a missing disease_diagnosis is dropped.
In this dataset the target is fully labelled (0 missing), so this guard is preventive and a no-op on the
current data.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_3_explanations', value=data_cleaning_3_explanations)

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
# ### C.1 New Feature "age_band"
#
# Several deficiencies are strongly age-dependent (rickets is paediatric, osteomalacia adult, B12 malabsorption
# rises with age). A coarse age band complements the continuous `age` feature and helps tree / linear models
# pick up non-linear age effects without having to split on it themselves.

# %%
age_bins   = [0, 12, 18, 35, 55, 120]
age_labels = ["child", "teen", "young_adult", "adult", "senior"]
df_eng["age_band"] = pd.cut(df_eng["age"], bins=age_bins, labels=age_labels, right=True, include_lowest=True)
df_eng["age_band"] = df_eng["age_band"].astype(str)

features_list_categorical.append("age_band")
features_list.append("age_band")

print(df_eng["age_band"].value_counts())

# %%
feature_engineering_1_explanations = """
age_band groups continuous age into clinically meaningful ranges (child, teen, young_adult, adult, senior).
This helps both linear and tree models pick up non-linear age effects (paediatric rickets, adult osteomalacia,
senior B12 malabsorption) without having to learn the split themselves.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown]
# ### C.3 New Feature "bmi_category"
#
# BMI affects vitamin D status (volumetric dilution in higher BMI, general malnutrition at low BMI). Binning
# into standard WHO BMI categories gives models a ready-made non-linear signal.

# %%
bmi_bins   = [0, 18.5, 25, 30, 100]
bmi_labels = ["underweight", "normal", "overweight", "obese"]
df_eng["bmi_category"] = pd.cut(df_eng["bmi"], bins=bmi_bins, labels=bmi_labels, right=False)
df_eng["bmi_category"] = df_eng["bmi_category"].astype(str).replace({"nan": "Unknown"})

features_list_categorical.append("bmi_category")
features_list.append("bmi_category")

print(df_eng["bmi_category"].value_counts())

# %%
feature_engineering_2_explanations = """
bmi_category bins the continuous BMI into the standard WHO ranges (underweight, normal, overweight, obese).
Underweight is associated with general malnutrition (elevated deficiency risk of many kinds) and higher BMI
with reduced serum vitamin D via volumetric dilution - both non-linear effects that this categorical feature
makes explicit.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_2_explanations', value=feature_engineering_2_explanations)

# %% [markdown]
# ### C.4 New Feature "total_nutrient_intake"
#
# An aggregate of all dietary intakes gives a simple "how well-nourished overall" signal that discriminates
# Healthy patients from any of the deficiency classes, independent of which specific nutrient is lacking.

# %%
intake_cols = [
    "vitamin_a_intake", "vitamin_c_intake", "vitamin_d_intake", "vitamin_e_intake",
    "vitamin_b12_intake", "folate_intake", "calcium_intake", "iron_intake",
]
df_eng["total_nutrient_intake"] = df_eng[intake_cols].sum(axis=1, skipna=True)

features_list_numeric.append("total_nutrient_intake")
features_list.append("total_nutrient_intake")

print(df_eng.groupby(target_name)["total_nutrient_intake"].describe().round(1))

# %%
feature_engineering_3_explanations = """
total_nutrient_intake sums the eight dietary intake columns into one "overall nourishment" score. Healthy
patients tend to have higher totals than any of the deficiency groups, so this feature gives linear models an
easy global signal they can combine with the individual intakes.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_3_explanations', value=feature_engineering_3_explanations)

# %% [markdown]
# ### C.n Fixing "Negative nutrient intakes"
#
# Intakes cannot physically be negative, but the synthetic-data Gaussian noise produced a few sub-zero values
# (flagged in EDA). I clip them to zero rather than dropping, since only the intake column is affected.

# %%
for col in intake_cols:
    n_neg = (df_eng[col] < 0).sum()
    if n_neg > 0:
        print(f"  {col:<25} clipping {n_neg} negative values to 0")
        df_eng[col] = df_eng[col].clip(lower=0)

# %%
feature_engineering_n_explanations = """
Dietary intake cannot be negative. A handful of rows had sub-zero values as an artefact of the synthetic-data
generation (Gaussian noise around a low mean). Clipping to zero preserves the row and restores a physically
valid value without dropping otherwise-usable data.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_n_explanations', value=feature_engineering_n_explanations)

# %% [markdown]
# ---
# ## D. Data Preparation for Modeling

# %% [markdown]
# ### D.1 Split Datasets
#
# The dataset arrives as a single CSV, so I must split it myself. The target is imbalanced (Night_Blindness
# ~4.6%, Scurvy ~3.0%), so I use a stratified split to preserve class proportions in all three sets. I use
# 70% train / 15% validation / 15% test, random_state=42 for reproducibility.

# %%
from sklearn.model_selection import train_test_split

X_all = df_eng.drop(columns=[target_name])
y_all = df_eng[target_name]

# First split off the test set (15%)
X_trainval, X_test, y_trainval, y_test = train_test_split(
    X_all, y_all,
    test_size=0.15,
    random_state=42,
    stratify=y_all,
)

# Then split train / validation so that validation is 15% of the full dataset
# => val fraction of the remaining 85% = 0.15 / 0.85
X_train, X_val, y_train, y_val = train_test_split(
    X_trainval, y_trainval,
    test_size=0.15 / 0.85,
    random_state=42,
    stratify=y_trainval,
)

print("Split sizes:")
print(f"  Train: {len(X_train):>5}  ({len(X_train)/len(X_all):.1%})")
print(f"  Val:   {len(X_val):>5}  ({len(X_val)/len(X_all):.1%})")
print(f"  Test:  {len(X_test):>5}  ({len(X_test)/len(X_all):.1%})")

print("\nClass distribution per split (share):")
dist = pd.concat(
    [y_train.value_counts(normalize=True).rename("train"),
     y_val.value_counts(normalize=True).rename("val"),
     y_test.value_counts(normalize=True).rename("test")],
    axis=1,
).round(3)
display(dist)

# %%
data_splitting_explanations = """
The dataset arrives as a single CSV so I split it into train / validation / test myself. Because the target
is imbalanced (Night_Blindness ~4.6%, Scurvy ~3.0%), I use a stratified split on the target so every split
preserves the original class proportions - otherwise the rare classes could be under- or entirely absent in
validation or test. Ratios: 70% train, 15% validation, 15% test, with random_state=42 for reproducibility.
Deduplication happened before the split so no patient leaks between sets.
"""

# %%
# Do not modify this code
print_tile(size="h3", key='data_splitting_explanations', value=data_splitting_explanations)

# %% [markdown]
# ### D.2 Data Transformation One-Hot Encoding of categorical features

# %%
categorical_cols_for_encoding = features_list_categorical  # includes engineered age_band, bmi_category

X_train = pd.get_dummies(X_train, columns=categorical_cols_for_encoding)
X_val   = pd.get_dummies(X_val,   columns=categorical_cols_for_encoding)
X_test  = pd.get_dummies(X_test,  columns=categorical_cols_for_encoding)

# Align validation and test columns to training columns (missing levels filled with 0)
X_val  = X_val.reindex(columns=X_train.columns, fill_value=0)
X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

print(f"Feature matrix after one-hot encoding: {X_train.shape[1]} columns")

# %%
data_transformation_1_explanations = """
Most regression/classification models cannot consume categorical strings directly. One-hot encoding turns each
level into its own 0/1 column without implying a spurious order between categories. I fit the set of columns
on the training split and reindex validation/test against it (filling missing levels with 0) so that the three
matrices share an identical column layout even if a rare level is absent from one of the splits.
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
data_transformation_2_explanations = """
Numerical features have very different native scales (age 0-100, intakes in the hundreds, serum markers in
the tens or hundreds). Distance- and gradient-based models (logistic regression, SVM, KNN, neural networks)
will otherwise be dominated by the largest-scale feature. StandardScaler centres each feature to mean 0 and
unit variance; the scaler is fit on the training split only and then applied to validation and test to avoid
leakage of their statistics into training.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_2_explanations', value=data_transformation_2_explanations)

# %% [markdown]
# ### D.4 Data Transformation Encoding of the target variable

# %%
from sklearn.preprocessing import LabelEncoder

target_encoder = LabelEncoder()
y_train = pd.Series(target_encoder.fit_transform(y_train), index=y_train.index, name=target_name)
y_val   = pd.Series(target_encoder.transform(y_val),       index=y_val.index,   name=target_name)
y_test  = pd.Series(target_encoder.transform(y_test),      index=y_test.index,  name=target_name)

print("Target class encoding:")
for i, cls in enumerate(target_encoder.classes_):
    print(f"  {i} -> {cls}")

# %%
data_transformation_3_explanations = """
The target disease_diagnosis is a string with five classes. Most scikit-learn and gradient-boosting
classifiers work most cleanly with an integer-encoded target. LabelEncoder (fit on the training split only)
gives a stable mapping we can invert later for reporting. The class-name mapping is printed so results can be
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

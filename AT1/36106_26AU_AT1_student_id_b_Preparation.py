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
    assignment="AT1",
)
#at.run() # Does hang kernel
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
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %%
# <Student to fill this section and then remove this comment>

# %% [markdown]
# ### 0.b Import Packages

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %%
import random
import numpy as np
random.seed(42)
np.random.seed(42)

# %% [markdown]
# ---
# ## A. Feature Selection
#

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Load training data
try:
  training_df = pd.read_csv(at.folder_path / "vehicles_price_training.csv")
  validation_df = pd.read_csv(at.folder_path / "vehicles_price_validation.csv")
  testing_df = pd.read_csv(at.folder_path / "vehicles_price_testing.csv")
except Exception as e:
  print(e)

# %% [markdown]
# ### A.1 Approach 1

# %%
# Approach 1: Use domain knowledge to categorize => perform EDA => clean/split/drop data => new features 

# Step 1: Formulate expectation

# Continuous numerical values:
numerical_cols = ['engine_capacity', 'fuel_consumption', 'kilometres_driven', 'price', 'manufacturing_year']

# Ordered categorical values:
ordinal_cols = ['engine_cylinders', 'doors', 'seats', 'building_number']

# Unordered categorical values:
categorical_cols = ['gender', 'vehicle_brand', 'vehicle_type', 'model_name', 'vehicle_condition', 'transmission_type', 'vehicle_colour', 'body_type', 'street_suffix', 'drive_type', 'fuel_type', 'location']

# Unique identifier columns / likely non-predictive columns:
other_cols = ['prefix', 'first_name', 'last_name', 'phone_number', 'email', 'secondary_address', 'street_name', 'vehicle_description']

# Step 2: Perform EDA

# Step 3: Clean/split/drop data based on EDA insights

# Drop vehicle_type column (from our categorical columns list, keep in dataset for now):
categorical_cols.remove('vehicle_type') # Redundant with body_type (and poluted with dealer names)
categorical_cols = categorical_cols + ['city', 'state'] # Split location into city and state
categorical_cols = categorical_cols + ['seat_color'] # Split seat color from vehicle color

# %%
# <Student to fill this section and then remove this comment>
feature_selection_1_insights = """
As the first approach I used domain knowledge to separate features into numerical, categorical, ordinal and other columns based on my expectation what relevance the data would have.

I used this approach as a starting point to explore each variable and investigate whether the features really contain the data I was expecting.

As described in the EDA section, I found various issues with the data, which led me to cleaning and separation steps. For instance, I split vehicle_color into an actual vehicle_color 
and seat color, because both information were contained in the same feature.

My idea was that all these features selected to be plausibel and containing clean data in the training set would be relevant for training the model.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_1_insights', value=feature_selection_1_insights)

# %% [markdown]
# ### A.2 Approach 2 - Visual Exploration of Features
#

# %%
numerical_cols_with_correlation_to_price = numerical_cols

categorical_cols_with_clear_correlation_to_price = ['vehicle_brand', 'model_name', 'seat_color', 'fuel_type', 'body_type', 'drive_type', 'state']

ordinal_cols_with_correlation_to_price = []

# %%
# <Student to fill this section>
feature_selection_2_insights = """
As the next approach, I performed visualization of all features against price for each dataset to gain an understanding which factors showed a (1) visual correlation
with price and (2) had comparable distributions in the provided datasets.

Evaluating for visual correlation with price first across numerical or categorical comparison led me to identify the following features in order of importance:
 - manufacturing year: positive correleation
 - mileage: negative correlation
 - fuel consumption: u-shaped association
 - and engine capacity.

Of the categorical data, the predictors (based on eyeballing it) in descending importance seem to be:
  - brand
  - model
  - seat color
  - Fuel Type, Body Type, Drive type, State of Sale

Mostly uncorrelated to sales price seem to be:
  - Transmission type
  - Gender of seller
  - Vehicle color
  - Street suffix
  - City of buyer
  - Number of Doors, Number of Seats

Comparing then the datasets against each other made me realize that the datasets are drastically different in distribution of all the mentioned features: Manufacturing 
year as the feature with strongest correlation (visually) is only present until 2017 in the testin dataset and testing and validation dataset contain only cars other than that.

How can we train a model if we have no corresponding data?

As I am not allowed to change the dataset splits, I am unsure how to proceed with this issue.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_2_insights', value=feature_selection_2_insights)

# %% [markdown]
# ### A.n Approach "Verification of Data Completeness"
#
# As a last step, I checked if the selected features are also present and viable in the testing and validation set. I found that the seat color information was damaged in the testing dataset. I don't know if I can deal with that, so I removed the column.

# %%
# <Student to fill this section and then remove this comment>

# %%
numerical_cols_with_data_completness = numerical_cols_with_correlation_to_price

categorical_cols_with_data_completeness = categorical_cols_with_clear_correlation_to_price.copy()
categorical_cols_with_data_completeness.remove('seat_color') # Seat color is damaged in testing dataset, so I remove it from the list of features with data completeness

ordinal_cols_with_correlation_to_price = []

# %%
# <Student to fill this section>
feature_selection_n_insights = """
As a last step, I checked if the selected features are also present and viable in the testing and validation set. 
I found that the seat color information was damaged in the testing dataset. I don't know if I can deal with that, so I removed the column.
Similarly, vehicle condition (USED, NEW, DEMO) would have likely helped a lot, but it isn't present in training, so we can't use this factor.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_n_insights', value=feature_selection_n_insights)

# %% [markdown]
# ### A.z Final Selection of Features

# %%
# <Student to fill this section and then remove this comment>

features_list = numerical_cols_with_correlation_to_price + categorical_cols_with_data_completeness + ordinal_cols_with_correlation_to_price

# %%
# <Student to fill this section and then remove this comment>
feature_selection_explanations = """
The final list of features have good correlation with price, make sense from a logical perspective and are present in all datasets.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %%
# Regex extractor with some basic validation
def extract_and_validate(df, source_col, regex, dtypes, require_match=True):
  extracted = df[source_col].str.extract(regex)

  had_text = df[source_col].notna()
  found_nothing = extracted.isna().all(axis=1)
  unmatched_rows = df[had_text & found_nothing]

  if not unmatched_rows.empty:
    bad_values = unmatched_rows[source_col].unique()
    error = f"Regex r'{regex}' failed for {len(unmatched_rows)} rows in '{source_col}'.\n" + \
            f"Problematic values: {bad_values[:10]}"
    
    if require_match:
      raise ValueError(error)
    else:
      print("Warning: " + error)

  if len(dtypes) != extracted.shape[1]:
    raise ValueError(f"Provided {len(dtypes)} dtypes, but regex found {extracted.shape[1]} capture groups.")

  for i, dt in enumerate(dtypes):
    if dt in [int, float, 'numeric']:
      extracted[i] = pd.to_numeric(extracted[i])
    else:
      extracted[i] = extracted[i].astype(dt)
      
  return extracted

def clean_data(df):

  df = df.copy()

  # Replace '' and '-' with NaN in the whole dataset
  df.replace(['-', ''], pd.NA, inplace=True)

  # For price column replace 'POA' with NaN:
  df['price'].replace('POA', pd.NA, inplace=True)

  # Replace newlines with space in the whole dataset:
  df.replace(r'\n', ' ', regex=True, inplace=True)

  # Trim whitespace from the whole dataset:
  df.replace(r'^\s+|\s+$', '', regex=True, inplace=True)

  # Drop vehicle_type because it contains a mix of body_type and dealer_name
  # df.rename(columns={'vehicle_type': 'dealer_name'}, inplace=True)
  df.drop(columns=['vehicle_type'], inplace=True)

  # Split body_color into body_color and seat_color (some data unfortunately look like "White / Black / Silver")
  # n=1 ensures that there is at most one split
  # df[['body_color', 'seat_color']] = df['vehicle_colour'].str.split(' / ', n=1, expand=True)
  df[['vehicle_colour', 'seat_color']] = extract_and_validate(
      df, 
      source_col='vehicle_colour', 
      regex=r'^(.*?)(?:\s*/\s*(.*))?$',
      dtypes=[str, str]
  )

  # Split engine_capacity into engine_cylinders and engine_size:
  # regex_pattern = r'(?:(\d+)\s*cyl)?(?:[,\s]*)?(?:(\d+(?:\.\d+)?)\s*L)?'
  # df[['engine_cylinders_from_capacity', 'engine_size']] = df['engine_capacity'].str.extract(regex_pattern).apply(pd.to_numeric)
  df[['engine_cylinders_from_capacity', 'engine_capacity']] = extract_and_validate(
      df,
      source_col='engine_capacity',
      regex=r'(?:(\d+)\s*cyl)?(?:[,\s]*)?(?:(\d+(?:\.\d+)?)\s*L)?',
      dtypes=[pd.Int64Dtype(), 'float']
  )

  # Engine capacity of '0 L' likely represents an electric cars
  df['engine_capacity'] = df['engine_capacity'].replace(0, pd.NA)

  # Extract cylinder count from engine_cylinders column:
  # Example data: '4 cyl', '6 cyl', '8 cyl', '5 cyl', '3 cyl', '12 cyl', '0 L', '2 cyl', '10 cyl', '-'
  # handle special case '0 L' which likely represents an electric car with 0 cylinders, treat as 0 cylinders
  df['engine_cylinders'] = df['engine_cylinders'].replace({'0 L': '0 cyl', '2 L': pd.NA})
  df['engine_cylinders'] = extract_and_validate(df, 'engine_cylinders', r'(\d+) cyl', [pd.Int64Dtype()])

  # Compare engine_cylinders_from_capacity with engine_cylinders to see if the new column we created from engine_capacity is consistent with the original engine_cylinders column:
  comparison = df[['engine_cylinders_from_capacity', 'engine_cylinders']].dropna()
  consistency_rate = (comparison['engine_cylinders_from_capacity'] == comparison['engine_cylinders']).mean()
  print(f"Consistency between engine_cylinders_from_capacity and engine_cylinders: {consistency_rate:.2%}")

  if consistency_rate < 0.99:
    raise ValueError("Data inconsistency: The engine_cylinders_from_capacity column is not consistent with the original engine_cylinders column. Please investigate further.")
  
  # Drop the extra engine_cylinders_from_capacity column since it is 100% consistent with the original engine_cylinders column:
  df.drop(columns=['engine_cylinders_from_capacity'], inplace=True)

  # Extract number of seats from doors column (some values reference seats):
  df['seats_from_doors'] = extract_and_validate(df, 'doors', r'(\d+) Seats', [pd.Int64Dtype()], require_match=False)

  # Set seat values to NA in doors column:
  df.loc[df['seats_from_doors'].notna(), 'doors'] = pd.NA
  
  # Extract number of doors from doors column:  
  df['doors'] = extract_and_validate(df, 'doors', r'(\d+) Doors', [pd.Int64Dtype()])
  
  # Extract number of seats from seats column:
  df['seats'] = extract_and_validate(df, 'seats', r'(\d+) Seats', [pd.Int64Dtype()])

  # Assert that all seats values are NA where seats_from_doors is not NA:
  if not df.loc[df['seats_from_doors'].notna(), 'seats'].isna().all():
    raise ValueError("Data inconsistency: Some rows have seat counts in both 'doors' and 'seats' columns.")
  
  # Backfill seats with values from doors column where seats is NA:
  df['seats'] = df['seats'].fillna(df['seats_from_doors'])

  # Drop the temporary seats_from_doors column:
  df.drop(columns=['seats_from_doors'], inplace=True)

  # Extract fuel consumption in L/100km from fuel_consumption column:
  df['fuel_consumption'] = extract_and_validate(df, 'fuel_consumption', r'(\d+\.?\d*) L / 100 km', ['float'])

  # Merge 4WD and AWD into one category in drive_type:
  df['drive_type'] = df['drive_type'].replace({'4WD': 'AWD'})

  # Separate city and state from location column:
  df[['city', 'state']] = extract_and_validate(df, 'location', r'^(.*?)(?:,\s*(.*))?$', [str, str])

  # state contains 'AU-VIC' instead 'VIC' at least once:
  df['state'] = df['state'].str.replace(r'^AU-(.*)$', r'\1', regex=True)

  # kilometers_driven contains '- / -' in the testing_df:
  df['kilometres_driven'] = df['kilometres_driven'].replace({'- / -': pd.NA})

  # Convert columns to numeric types:
  for col in ['kilometres_driven', 'price', 'manufacturing_year', 'engine_capacity', 'fuel_consumption', 'engine_cylinders', 'doors', 'seats']:
    non_numeric = pd.to_numeric(df[col], errors='coerce').isna() & df[col].notna()
    if non_numeric.any():
      bad_values = df.loc[non_numeric, col].unique()
      print(f"Warning: Column '{col}' contains values that cannot be converted to numeric: {bad_values[:10]}")  

    df[col] = pd.to_numeric(df[col], errors='raise')

  # Sanity check:

  # All numerical categories are now numerical:
  for col in numerical_cols:
    if not pd.api.types.is_numeric_dtype(df[col]):
      raise ValueError(f"Column {col} is not numeric after cleaning.")
    
  for col in ordinal_cols:
    if not pd.api.types.is_numeric_dtype(df[col]):
      raise ValueError(f"Column {col} is not numeric after cleaning.")

  return df

training_df = clean_data(training_df)
validation_df = clean_data(validation_df)
testing_df = clean_data(testing_df)

# %% [markdown]
# ---
# ## B. Data Cleaning

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets
try:
  training_df_clean = training_df[features_list].copy()
  validation_df_clean = validation_df[features_list].copy()
  testing_df_clean = testing_df[features_list].copy()
except Exception as e:
  print(e)

# %% [markdown]
# ### B.1 Fixing "\<describe_issue_here\>"

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
data_cleaning_1_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_1_explanations', value=data_cleaning_1_explanations)

# %% [markdown]
# ### B.2 Fixing "\<describe_issue_here\>"

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
data_cleaning_2_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_2_explanations', value=data_cleaning_2_explanations)

# %% [markdown]
# ### B.3 Fixing "\<describe_issue_here\>"

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
data_cleaning_3_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_3_explanations', value=data_cleaning_3_explanations)

# %% [markdown]
# ### B.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to other issues in this section

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
data_cleaning_n_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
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
  training_df_eng = training_df_clean.copy()
  validation_df_eng = validation_df_clean.copy()
  testing_df_eng = testing_df_clean.copy()
except Exception as e:
  print(e)

# %% [markdown]
# ### C.1 New Feature "Age at sale"
#
#

# %%
training_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - training_df_eng['manufacturing_year']
validation_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - validation_df_eng['manufacturing_year']
testing_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - testing_df_eng['manufacturing_year']

# Remove all cars older than 7 years because our business objective is to predict the price of cars after 3 years.
training_df_eng = training_df_eng[training_df_eng['age_at_sale'] <= 7]
validation_df_eng = validation_df_eng[validation_df_eng['age_at_sale'] <= 7]
testing_df_eng = testing_df_eng[testing_df_eng['age_at_sale'] <= 7]

features_list.append('age_at_sale')
features_list.remove('manufacturing_year') # Remove manufacturing year since age at sale is more relevant for our business objective and has better data quality in the testing dataset than manufacturing year

# %%
# <Student to fill this section and then remove this comment>
feature_engineering_1_explanations = """
I rescaled the manufacturing year feature into an age at sale feature and removed all cars older than 7 years because our business objective is to predict the price of cars after 3 years.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown]
# ### C.3 New Feature "Reduce number of categories"
#
#
#
#
#

# %%

for col in categorical_cols_with_data_completeness:

    counts = training_df_eng[col].value_counts(normalize=True).cumsum()
    keep_categories = counts[counts <= 0.80].index

    print(f"{col}: keeping {len(keep_categories)} categories, "
          f"collapsing {training_df_eng[col].nunique() - len(keep_categories)} into 'Other'")

    # Apply consistently across all splits
    for df in [training_df_eng, validation_df_eng, testing_df_eng]:
        df[col] = df[col].where(df[col].isin(keep_categories), other='Other')

# %%
# <Student to fill this section and then remove this comment>
feature_engineering_2_explanations = """
For all categorical features we don't know if the testing and validation data set will contain other values, we must will put 20% of categories into an "other" category.

If we don't do this, and there are new car brands, car models, seat colors, the model won't know how to predict. We will use the smallest categories for this.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_2_explanations', value=feature_engineering_2_explanations)

# %% [markdown]
# ### C.4 New Feature "\<put_name_here\>"
#
#

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
feature_engineering_3_explanations = """
Provide some explanations on why you believe it is important to create this feature and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_3_explanations', value=feature_engineering_3_explanations)

# %% [markdown]
# ### C.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to new features in this section

# %%
# <Student to fill this section and then remove this comment>

# We must drop all rows with missing target variable (price) in the datasets
training_df_eng = training_df_eng.dropna(subset=['price'])
validation_df_eng = validation_df_eng.dropna(subset=['price'])
testing_df_eng = testing_df_eng.dropna(subset=['price'])

# %%
# <Student to fill this section and then remove this comment>
feature_engineering_n_explanations = """
Provide some explanations on why you believe it is important to create this feature and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_n_explanations', value=feature_engineering_n_explanations)

# %% [markdown]
# ---
# ## D. Data Preparation for Modeling

# %%
target_name = 'price'

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets

try:
  X_train = training_df_eng.copy()
  X_val = validation_df_eng.copy()
  X_test = testing_df_eng.copy()

  y_train = X_train.pop(target_name)
  y_val = X_val.pop(target_name)
  y_test = X_test.pop(target_name)
except Exception as e:
  print(e)

# %% [markdown]
# ### D.1 Data Transformation One Hot Encoding of all categorical features
#

# %%
# One-hot encode all splits
X_train = pd.get_dummies(X_train, columns=categorical_cols_with_data_completeness)
X_val = pd.get_dummies(X_val, columns=categorical_cols_with_data_completeness)
X_test = pd.get_dummies(X_test, columns=categorical_cols_with_data_completeness)

# Force validation and test to have the same columns as training
X_val = X_val.reindex(columns=X_train.columns, fill_value=0)
X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

print("New column names: ", X_train.columns.tolist())

# %%
# <Student to fill this section and then remove this comment>
data_transformation_1_explanations = """
Regression models cannot accept categorical features directly, we must turn them into numbers. We must not use label encoding because that would imply an order in the categories which doesn't exist. One-hot encoding is a common approach to encode categorical variables without implying any order.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_1_explanations', value=data_transformation_1_explanations)

# %% [markdown]
# ### D.2 Data Transformation scaling of all numerical features

# %%
# Apply skew-reduction only to kilometres_driven
import numpy as np
for df in [X_train, X_val, X_test]:
    df['kilometres_driven'] = df['kilometres_driven'].apply(lambda x: np.log1p(x) if pd.notna(x) else x)

numeric_cols_to_scale = ["engine_capacity", "fuel_consumption", "age_at_sale", "kilometres_driven"]

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train[numeric_cols_to_scale] = scaler.fit_transform(X_train[numeric_cols_to_scale])
X_val[numeric_cols_to_scale] = scaler.transform(X_val[numeric_cols_to_scale])
X_test[numeric_cols_to_scale] = scaler.transform(X_test[numeric_cols_to_scale])

# %%
# <Student to fill this section and then remove this comment>
data_transformation_2_explanations = """
Many linear machine larning models use distance based metrics and are sensitive to the scale of the features.
We therefor must ensure that the features are scaled appropriately to ensure one feature isn't automatically deemed more important than 
another just because of the inherent scale of data (e.g. number of seats 0 to 5 vs mileage 0 to 200000).

The scaling method most robust against outliers is standard deviation-based scaling, which maps one standard deviation around the mean to the range [-1, 1].

Using this transformation should improve the ability of models to learn to utilize all features.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_2_explanations', value=data_transformation_2_explanations)

# %% [markdown]
# ### D.3 Data Transformation <put_name_here>
#

# %%
# <Student to fill this section and then remove this comment>
data_transformation_3_explanations = """
Provide some explanations on why you believe it is important to perform this data transformation and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_3_explanations', value=data_transformation_3_explanations)

# %% [markdown]
# ### D.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to data preparation in this section

# %%
# <Student to fill this section and then remove this comment>

# %%
# <Student to fill this section and then remove this comment>
data_transformation_n_explanations = """
Provide some explanations on why you believe it is important to perform this data transformation and its impacts
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_n_explanations', value=data_transformation_n_explanations)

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

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

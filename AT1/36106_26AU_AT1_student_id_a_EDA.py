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
# Modified to be able to run this code locally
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
#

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
# %pip install -q scikit-learn pandas matplotlib altair vl-convert-python

# %% [markdown]
# ### 0.b Import Packages

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %%
import random
import numpy as np
alt.data_transformers.enable("vegafusion")
alt.renderers.enable('png')
random.seed(42)
np.random.seed(42)

# %% [markdown]
# ---
# ## A. Project Description
#

# %%
business_objective = """
We are RentACar! Australia's newest car rental company. We are looking to expand our business and
want to have a clear understanding of the resale value of different car brands and model considering our
unique constraints.

Because we are a rental company, we usually sell cars early (within 3 years) at a relatively high 
mileage (100,000 km or more). Our cars are primarily automatic transmission, have white and silver colors and
are exclusively gas powered. We do offer some luxury options, but the core category of cars are SUVs, small cars
and some sedans.

Our business objective is to accuractely - i.e. within +/- 20% - predict the resale value of cars that we are looking 
to purchase for our fleet.

The prediction will be used to calculate depreciation of our fleet and thus directly impact our balance sheet.
Mispredictions (in particular overestimation) will lead to shortfalls in cashflow and profitability.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_objective', value=business_objective)

# %% [markdown]
# ---
# ## B. Dataset Understanding (Global Interpretation)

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
# ### B.1 Explore Training Set

# %%
# Print size of the datasets:
print(f"Dataset sizes: training={training_df.shape}, validation={validation_df.shape}, testing={testing_df.shape}")

# %%
# Show head of the training dataset:
training_df.head().T

# From the first look, the data looks good. There is a surprising duplication of vehicle_type and body_type and vehicle color seems to contain two values (separated by a slash).

# %%
# Let's look at column types and missing values:
training_df.info()

# Interestingly price and kilometers_driven aren't numerical columns. This means there might be unexpected values in these columns.
# The ordinal column seats and doors, are still showing as object types.

# %%
# Print all column names:
print(training_df.columns)

# %%
# Most columns are of type object, making them hard to handle.

# Let's look at how many unique values there are in each column and overall values are there in each column:
training_df.describe(include='all').T

# Many categorical columns have more unique values than expected, e.g. vehicle type has 307 unique values.

# %%
# To assess, let look at the categorical columns. First, for all categorical columns with less than 20 unique values, show value counts to inspect.
for col in training_df.columns:
  if training_df[col].dtype == 'object' and training_df[col].nunique() < 20:
    print(training_df[col].value_counts())
    print("")

# %%
# This analysis already showed us a couple quirky things. The doors column contains seat values. Engine_cylinders contains a '0 L' value.

# A lot of the columns thus aren't how we would expect them. 

# Let's try to define our expectations:

# We split columns into our expectation of numerical, ordinal, categorical and others

# ['prefix', 'first_name', 'last_name', 'gender', 'phone_number', 'email', 
#  'vehicle_description', 'vehicle_brand', 'manufacturing_year',
#  'model_name', 'vehicle_type', 'vehicle_condition', 'transmission_type',
#  'engine_capacity', 'drive_type', 'fuel_type', 'fuel_consumption',
#  'kilometres_driven', 'vehicle_colour', 'secondary_address',
#  'building_number', 'street_name', 'street_suffix', 'location',
#  'engine_cylinders', 'body_type', 'doors', 'seats', 'price'],

# Continuous numerical values:
numerical_cols = ['engine_capacity', 'fuel_consumption', 'kilometres_driven', 'price', 'manufacturing_year']

# Ordered categorical values:
ordinal_cols = ['engine_cylinders', 'doors', 'seats', 'building_number']

# Unordered categorical values:
categorical_cols = ['gender', 'vehicle_brand', 'vehicle_type', 'model_name', 'vehicle_condition', 'transmission_type', 'vehicle_colour', 'body_type', 'street_suffix', 'drive_type', 'fuel_type', 'location']

# Unique identifier columns:
other_cols = ['prefix', 'first_name', 'last_name', 'phone_number', 'email', 'secondary_address', 'street_name', 'vehicle_description']

missing_cols = set(training_df.columns) - set(numerical_cols + ordinal_cols + categorical_cols + other_cols)
if missing_cols:
  raise ValueError(f"Warning: The following columns are not included in any split: {missing_cols}")

if len(numerical_cols) + len(ordinal_cols) + len(categorical_cols) + len(other_cols) != len(training_df.columns):
  raise ValueError("Warning: Column counts don't add up. Please check the column splits.")

if len(set(numerical_cols + ordinal_cols + categorical_cols + other_cols)) < len(training_df.columns):
  raise ValueError("Warning: Column splits are not mutually exclusive. Please check the column splits.")


# %%
# Inspect the columns which we would expect to be numerical but which aren't (mileage, price, fuel consumption):

def check_numerical_columns(df, cols):
  print("Checking numerical columns:")
  for col in cols:
    print(f"Column: {col}")
    values = pd.to_numeric(df[col], errors="coerce")

    any_na = values.isna() & ~df[col].isna()
    invalid_values = df.loc[any_na, col].drop_duplicates()

    if len(invalid_values) > 0:
      print(invalid_values.sample(min(15, len(invalid_values))))
    else:
      print("All values can be converted to numeric.")
      display(df[col].describe())
    print("")
  print("")

check_numerical_columns(training_df, numerical_cols)


# %% [markdown]
# One core issue is that missing values are encoded as empty or '-' strings, which we need to handle.
#
# Engine capacity (usually someting like 2.0 liters) is stored together with engine cylinders.
#
# fuel conumption is encoded as a string with 'L / 100km' suffix.

# %%
# We will have to the following to globally replace '-' and empty strings with NaN:
# training_df.replace(['-', '', 'POA'], pd.NA, inplace=True)

# then we can try to infer columns again:
#for col in ['kilometres_driven', 'price', 'manufacturing_year']:
#  training_df[col] = pd.to_numeric(training_df[col], errors='raise')

# Get only those 3 columns:
# training_df[['kilometres_driven', 'price', 'manufacturing_year']].describe()

# %%
# Inspect all columns which we expected to be categorical
# Show a sub-sample for those with more than 15 categories

def check_categorical_columns(df, cols):
  print("Checking categorical columns:")
  for col in cols:
    nunique = df[col].nunique()
    unique = df[col].unique()
    if nunique > 15:
      
      print(f"Column '{col}' (n={nunique}): {", ".join(pd.Series(unique).sample(15).astype(str))}")
    else:
      print(f"Column '{col}' (n={nunique}): {", ".join(unique.astype(str))}")
  print("")

check_categorical_columns(training_df, categorical_cols)

# %%
# vehicle type seems peculiar with over 300 unique values, let's look at all unique values where vehicle type and body type differ:
display(training_df[training_df['vehicle_type'] != training_df['body_type']]['vehicle_type'].value_counts())

# How many rows are there in total where vehicle type and body type differ?
valid_dealer_info = (training_df['vehicle_type'] != training_df['body_type']).sum()
print(f"Number of rows where vehicle type and body type differ: {valid_dealer_info} of {len(training_df)} total rows ({valid_dealer_info / len(training_df):.2%})")

# in training and validation data same questions:
validation_df[validation_df['vehicle_type'] != validation_df['body_type']]['vehicle_type'].value_counts()

valid_dealer_info_val = (validation_df['vehicle_type'] != validation_df['body_type']).sum()
print(f"Number of rows where vehicle type and body type differ in validation data: {valid_dealer_info_val} of {len(validation_df)} total rows ({valid_dealer_info_val / len(validation_df):.2%})")

valid_dealer_info_test = (testing_df['vehicle_type'] != testing_df['body_type']).sum()
print(f"Number of rows where vehicle type and body type differ in testing data: {valid_dealer_info_test} of {len(testing_df)} total rows ({valid_dealer_info_test / len(testing_df):.2%})")

# Do we see the same dealers in the training, validation and testing data?
dealers_training = training_df[training_df['vehicle_type'] != training_df['body_type']]['vehicle_type']

print("Unique dealers in training data:", dealers_training.nunique())
dealers_validation = validation_df[validation_df['vehicle_type'] != validation_df['body_type']]['vehicle_type']
print("Unique dealers in validation data:", dealers_validation.nunique())
dealers_testing = testing_df[testing_df['vehicle_type'] != testing_df['body_type']]['vehicle_type']
print("Unique dealers in testing data:", dealers_testing.nunique())

# Are the dealers in the validation and testing data also present in the training data?
dealers_in_validation = set(dealers_validation.unique())
dealers_in_testing = set(dealers_testing.unique())
dealers_in_training = set(dealers_training.unique())

print(f"Dealers in validation data that are also in training data: {len(dealers_in_validation & dealers_in_training)} of {len(dealers_in_validation)} ({len(dealers_in_validation & dealers_in_training) / len(dealers_in_validation):.2%})")
print(f"Dealers in testing data that are also in training data: {len(dealers_in_testing & dealers_in_training)} of {len(dealers_in_testing)} ({len(dealers_in_testing & dealers_in_training) / len(dealers_in_testing):.2%})")

# Summary verdict: it isn't useful to use these dealer names for anything, we will drop the entire column, because body_type is a column without these issues.

# Drop vehicle_type column (from our categorical columns list, keep in dataset for now):
categorical_cols.remove('vehicle_type')

# %%
# <Student to fill this section and then remove this comment>
training_set_insights = """

The training dataset contains 29 columns and 8774 rows of data describing individual sales made of used cars likely from car dealers to individuals.

The dataset covers a wide range of car brands (~50), models (~300), mileages (0 to over 500,000 km), manufacturing years (1940 to 2017), and prices (0 to over 1m AUD).

The data set contains a large number of data quality issues in pretty much all columns, including missing values, wrong data types, and outliers:

- Missing values: Missing values are encoded in various ways, including empty strings, '-', 
  'POA' (price on application), '0 L' for engine capacity of electric vehicles, etc.
- Several ordinal and numerical columns contain suffixes (e.g. '4 Seats' in the seats column or 
  '8.5 L / 100 km' in the fuel_consumption column) or 
  are mixed with other information ('4 Cyl, 2 L' in the engine_capacity column).
- Outliers such as a care manufactured in 1940 or a car sold for over 1m AUD will have to be taken into account.
- Multiple independent factors are stored in one column: vehicle_color contains both the body color and the color of the seats.
- Data stored in wrong columns:
  - The column doors contains some values which reference the number of seats.
  - The 'vehicle_type' column contains dealer names in over 10% of all entries.
- Duplicate labels: The drive_type column references both 4WD and AWD which are usually used interchangeably.
- Unprintable characters: Some data contains newlines.
- Some categorical columns might see collapsed category labels: For instance model_name column could not differentiate between the Ford Aspire and Mitsubishi Aspire.

The training dataset also contains unbalanced columns or underrepresented categories for which predication will be hard to make. Most notably:

- The dataset is almost exclusively made up of used cars (>99%)
- Rare body types such as commercial, convertible, coupe and people mover represent less than 5% each of the training data.
- Fuel types such as electric, hybrid, LPG, leaded petrol in aggregate represent less than 5% of the training data.
- Cylinder counts different from 4 and 6 are represented with less than 10% of total data.
- Doors and seats are heavily focused on 4 or 5 doors and 5 or 7 seats.

Last, the dataset contains personally identifiable information (PII) such as first name, 
last name, email and phone numbers and street addresses. The dataset does not contain chain of custody for the
lawful collection of such data and thus raises ethical concerns regarding privacy and data protection.
For the purpose of this assignment, I will assume that the data was lawfully collected and that stripping the PII
or anonymizing it sufficiently (for instance trimming locations to state level only) is an appropriate 
strategy to mitigate.

"""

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

# Based on this we can devise the following clean up steps:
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

training_df_cleaned = clean_data(training_df)
validation_df_cleaned = clean_data(validation_df)
testing_df_cleaned = clean_data(testing_df)

new_ordinal_columns = []
new_categorical_columns = ['city', 'state', 'seat_color']

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='training_set_insights', value=training_set_insights)

# %% [markdown]
# ### B.2 Explore Validation Set
#

# %%
# We repeat the analysis for the validation set:

check_numerical_columns(validation_df, numerical_cols)
check_categorical_columns(validation_df, categorical_cols)
check_categorical_columns(validation_df, ordinal_cols)

validation_df.describe(include='all').T


# %%
# Check if column names and types match between training and validation set:
def check_columns_match(df1, df2):
  if df1.columns.tolist() != df2.columns.tolist():
    print(f"WARN: Columns in first dataframe but not in other: {set(df1.columns) - set(df2.columns)}")
    print(f"WARN: Columns in second dataframe but not in first: {set(df2.columns) - set(df1.columns)}")

  if not df1.dtypes.equals(df2.dtypes):
    
    for col in df1.columns:
      if df1[col].dtype != df2[col].dtype:
        print(f"WARN: Column '{col}' has type {df1[col].dtype} in first dataframe and {df2[col].dtype} in second dataframe.") 
  
check_columns_match(training_df, validation_df)

# %% [markdown]
#

# %%
# Repeat some of the column type interference again:

# Inspect the columns which we would expect to be numerical but which aren't (mileage, price, fuel consumption):
for col in numerical_cols:
  # Show 5 random samples of the column which can't be converted to numeric:
  print(f"Column: {col}")
  values = pd.to_numeric(training_df[col], errors='coerce')

  any_na = values.isna().any()
  if any_na:
    print(training_df[values.isna()][col].sample(5))
  else:
    print("All values can be converted to numeric.")
  print("")

# %% [markdown]
# Looks mostly identical to the training set, with the same issues around price, fuel_consumption and engine_capacity.

# %%
validation_df.info()

# %%
validation_df.describe(include='all').T

# %%
# %pip install -q vegafusion "pyarrow>=10.0.1"
# %pip install -q "vl-convert-python>=1.6.0"

import random
import pandas as pd
import numpy as np
import altair as alt

random.seed(42)
np.random.seed(42)
alt.data_transformers.enable("vegafusion")

# Create a combined copy for visualization
plot_df = pd.concat([
    training_df_cleaned.assign(Dataset='Training'),
    validation_df_cleaned.assign(Dataset='Validation'),
    testing_df_cleaned.assign(Dataset='Testing')
])

# ==========================================
# 1. NUMERICAL COMPARISON (Grouped Bar)
# ==========================================
def get_nice_bin_step(col, col_min, col_max):
    """Calculates human-readable bin intervals, targeting ~25 bins."""
    if 'year' in col.lower():
        return 1 if (col_max - col_min) <= 40 else 5
    
    target_step = (col_max - col_min) / 25
    if target_step <= 0: return 1
    
    magnitude = 10 ** np.floor(np.log10(target_step))
    residual = target_step / magnitude
    
    if residual < 1.5: factor = 1
    elif residual < 3.5: factor = 2
    elif residual < 7.5: factor = 5
    else: factor = 10
        
    return factor * magnitude


def plot_numerical_comparison(df, col, trim_outliers=False):
    plot_data = df.copy()
    title_prefix = "Original"

    if trim_outliers:
        q_low = df[col].quantile(0.01)
        q_high = df[col].quantile(0.99)
        if q_low < q_high:
            plot_data = plot_data[(plot_data[col] >= q_low) & (plot_data[col] <= q_high)]
        title_prefix = f"Trimmed (1%–99% | Range: {q_low:,.0f}–{q_high:,.0f})"

    is_year = 'year' in col.lower()
    axis_format = 'd' if is_year else ',d' 

    if plot_data.empty or plot_data[col].nunique() < 2:
        text_df = pd.DataFrame({'text': ['No data to display in this range']})
        empty_hist = alt.Chart(text_df).mark_text(size=14, align='center').encode(text='text:N').properties(width=500, height=250, title=f"{title_prefix} {col} Distribution")
        empty_box = alt.Chart(text_df).mark_text(size=14, align='center').encode(text='text:N').properties(width=150, height=250, title=f"{col} Outliers")
        return (empty_hist | empty_box).resolve_scale(y='independent')

    col_min, col_max = plot_data[col].min(), plot_data[col].max()
    bin_step = get_nice_bin_step(col, col_min, col_max)
    
    bin_min = np.floor(col_min / bin_step) * bin_step
    bin_max = np.ceil(col_max / bin_step) * bin_step
    bins = np.arange(bin_min, bin_max + (bin_step * 0.5), bin_step)

    records = []
    for ds_name, grp in plot_data.groupby('Dataset'):
        counts, _ = np.histogram(grp[col].dropna(), bins=bins)
        total = counts.sum()
        for i in range(len(counts)):
            if counts[i] > 0 and total > 0:
                records.append({'Dataset': ds_name, 'bin_start': bins[i], 'proportion': counts[i] / total})
    binned = pd.DataFrame(records)

    if binned.empty:
        text_df = pd.DataFrame({'text': ['No data to display in this range']})
        empty_hist = alt.Chart(text_df).mark_text(size=14, align='center').encode(text='text:N').properties(width=500, height=250, title=f"{title_prefix} {col} Distribution")
        box = alt.Chart(plot_data).mark_boxplot(extent=1.5).encode(x='Dataset:N', y=f"{col}:Q", color='Dataset:N').properties(width=150, height=250, title=f"{col} Outliers")
        return (empty_hist | box).resolve_scale(y='independent')

    if is_year:
        binned['bin_label'] = binned['bin_start'].astype(int).astype(str)
    else:
        binned['bin_label'] = binned['bin_start'].apply(lambda x: f"{x:,.0f}")
        
    sort_df = binned[['bin_start', 'bin_label']].drop_duplicates()
    sort_order = sort_df.sort_values('bin_start')['bin_label'].tolist()

    hist = alt.Chart(binned).mark_bar().encode(
        x=alt.X('bin_label:N', sort=sort_order, title=f"{col} (Bin Start, Step Size: {bin_step:,.0f})", axis=alt.Axis(labelAngle=-45)),
        xOffset='Dataset:N',
        y=alt.Y('proportion:Q', title='Proportion', axis=alt.Axis(format='%', grid=True)),
        color='Dataset:N',
        tooltip=['Dataset:N', alt.Tooltip('bin_label:N', title='Bin Start'), alt.Tooltip('proportion:Q', format='.1%', title='Share')]
    ).properties(width=500, height=250, title=f"{title_prefix} {col} Distribution")

    # --- FINAL WISH CHANGES APPLIED HERE ---
    box = alt.Chart(plot_data).mark_boxplot(extent=1.5).encode(
        x='Dataset:N',
        y=alt.Y(f"{col}:Q", title=col, 
                axis=alt.Axis(
                    format=axis_format,  # Ensures '100,000' format instead of '1e5'
                    grid=True,           # Enables major grid lines
                    tickCount=20         # Adds minor grid lines by suggesting more ticks
                ), 
                scale=alt.Scale(zero=False)
        ),
        color='Dataset:N'
    ).properties(width=150, height=250, title=f"{col} Outliers")

    return (hist | box).resolve_scale(y='independent')


# ==========================================
# 2. CATEGORICAL & 3. ORDINAL (Unchanged)
# ==========================================
def plot_categorical_comparison(df, col, training_ref_df):
    temp_df = df.copy()
    null_mappings = {'<NA>': 'Missing', 'nan': 'Missing', 'None': 'Missing'}
    temp_df[col] = temp_df[col].astype(str).replace(null_mappings).fillna('Missing')
    train_ref = training_ref_df[col].astype(str).replace(null_mappings).fillna('Missing')
    counts = train_ref[train_ref != 'Missing'].value_counts()
    top_9 = counts.index.tolist()[:9]
    temp_df['PlotCategory'] = temp_df[col].apply(lambda x: x if x in top_9 or x == 'Missing' else 'Other')
    sort_order = ['Missing'] + top_9
    if (temp_df['PlotCategory'] == 'Other').any():
        sort_order.append('Other')
    return alt.Chart(temp_df).transform_joinaggregate(Total='count()', groupby=['Dataset']).transform_calculate(Pct="1 / datum.Total").mark_bar().encode(
        x=alt.X('PlotCategory:N', sort=sort_order, title=col, axis=alt.Axis(labelAngle=-45)),
        xOffset='Dataset:N',
        y=alt.Y('sum(Pct):Q', axis=alt.Axis(format='%', grid=True), title='Proportion'),
        color='Dataset:N',
        tooltip=['Dataset:N', 'PlotCategory:N', alt.Tooltip('sum(Pct):Q', format='.1%')]
    ).properties(width=500, height=250, title=f"Categorical: {col}")

def plot_ordinal_comparison(df, col):
    temp_df = df.copy()
    valid_vals = df[col].dropna().unique()
    try:
        valid_vals = sorted(valid_vals, key=float) 
    except ValueError:
        valid_vals = sorted(valid_vals)
    ordered_strings = [str(v) for v in valid_vals]
    null_mappings = {'<NA>': 'Missing', 'nan': 'Missing', 'None': 'Missing'}
    temp_df[col] = temp_df[col].astype(str).replace(null_mappings).fillna('Missing')
    sort_order = ['Missing'] + ordered_strings
    return alt.Chart(temp_df).transform_joinaggregate(Total='count()', groupby=['Dataset']).transform_calculate(Pct="1 / datum.Total").mark_bar().encode(
        x=alt.X(f'{col}:N', sort=sort_order, title=col, axis=alt.Axis(labelAngle=0)),
        xOffset='Dataset:N',
        y=alt.Y('sum(Pct):Q', axis=alt.Axis(format='%', grid=True), title='Proportion'),
        color='Dataset:N',
        tooltip=['Dataset:N', f'{col}:N', alt.Tooltip('sum(Pct):Q', format='.1%')]
    ).properties(width=500, height=250, title=f"Ordinal: {col}")

# ==========================================
# EXECUTION LOOPS
# ==========================================
print("--- NUMERICAL COMPARISONS ---")
for col in numerical_cols:
    if col in plot_df.columns:
        print(f"Plotting column: {col}")
        display(plot_numerical_comparison(plot_df, col, trim_outliers=False))
        display(plot_numerical_comparison(plot_df, col, trim_outliers=True))
        print("-" * 100)

print("\n--- CATEGORICAL COMPARISONS ---")
for col in categorical_cols + new_categorical_columns:
    if col in plot_df.columns:
        display(plot_categorical_comparison(plot_df, col, training_df_cleaned))

print("\n--- ORDINAL COMPARISONS ---")
for col in ordinal_cols + new_ordinal_columns:
    if col in plot_df.columns:
        display(plot_ordinal_comparison(plot_df, col))

# %%
validation_set_insights = """

The validation set also contains 29 columns but only 2615 rows. The validation set contains the same columns and data types as the training set, there are no additional or missing columns.

The validation set contains the same issues as the training set and doesn't seem to introduce additional classes of issues.

The validation set noteably deviations from the training set in the following ways:

- The validation set contains exclusively used cars manufactured in 2019 and 2020 (the training set ends in 2017).
- Consequently and importantly, the cars have driven less than half the kilometers on average, 
  are more than 50% more expensive on average.
- Many other parameters are also affected by the different manufacturing date, for instance 
  - the fraction of electric and hybrid vehicles is higher, which are mostly absent from the training dataset.
  - There are even less manual transmission vehicles in the validation set than in the training set.
  - The share of SUV is higher, reflecting the increased popularity of larger vehicles.
  - The share of front wheel drives is higher.


"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='validation_set_insights', value=validation_set_insights)

# %% [markdown]
# ### B.3 Explore Testing Set
#
# We will redo most the analysis again.

# %%

df = testing_df.copy()
from IPython.display import display

print(df.info())

display(df.describe(include='all').T)

check_columns_match(training_df, df)

check_numerical_columns(df, numerical_cols)
check_categorical_columns(df, categorical_cols)
check_categorical_columns(df, ordinal_cols)

# %%
# <Student to fill this section and then remove this comment>
testing_set_insights = """

The testing set contains 29 columns and 2647 rows. It is structurally similar to the validation 
and training dataset. Notably, it contains the same data quality issues (plus one additional quirk in the kilometers driven column).

The testing data deviates from the training and validation dataset in two important ways:

- The testing set contains only cars manufactured in 2022 and 2023, which is thus newer than both the training and validation set.
- Only less than 40% of the cars in the testing dataset are used cars (in comparison to 100% for testing and validation). A substantial fraction of cars in the testing dataset are "NEW" and "DEMO" cars.

Many factors consequently substantially deviate from the training and validation set, notably:

- Prices of the cars are on average 50k (vs. 20k on average for training dataset).
- The cars have driven on average less than 5k kilometers (vs. over 100k kilometers on the training dataset).
- More cars are listed as using premium fuels or are electric.

"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='testing_set_insights', value=testing_set_insights)

# %% [markdown]
# ---
# ## C. Feature Understanding (Local Interpretation)

# %% [markdown]
# ### C.1 Explore Target Variable
#

# %%
# Save the name of column used as the target variable and call it `target_name`
target_name = 'price'

# %%
# Print summary statistics on the target variable in the training set:
# pd.options.display.float_format = None # '{:.2f}'.format
training_df_cleaned[[target_name]].describe().round(0)

# %%
# Plot the 99% distribution of the three datasets to compare them:
col = 'price'
print(f"Plotting column: {col}")
display(plot_numerical_comparison(plot_df, col, trim_outliers=True))

# %%
# The histogram and boxplot already show us how different the datasets are, but let's just print some more descriptive stats to have hard numbers.
percentiles = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

def display_side_by_side_numerical_stats(df, col, percentiles_list):
    """
    Calculates and displays descriptive statistics for a column, 
    grouped by 'Dataset', in a side-by-side format.
    """
    # 1. Group by 'Dataset' and get descriptive statistics.
    # The result is a DataFrame with 'Dataset' as the index.
    stats_df = df.groupby('Dataset')[col].describe(percentiles=percentiles_list)
    
    # 2. Transpose the DataFrame to make 'Dataset' the columns.
    stats_df = stats_df.T
    
    # 3. Robustly reorder columns to a standard order ('Training', 'Validation', 'Testing')
    # This prevents errors if a dataset is missing from the input DataFrame.
    canonical_order = ['Training', 'Validation', 'Testing']
    existing_cols_in_order = [c for c in canonical_order if c in stats_df.columns]
    stats_df = stats_df[existing_cols_in_order]
    
    # 4. Apply nice formatting for readability
    # For 'manufacturing_year', we don't want commas (e.g., 2,023)
    num_format = "{:,.0f}" if col != 'manufacturing_year' else "{:.0f}"
    
    styled_df = stats_df.style.format(num_format).set_caption(f"<b>Descriptive Statistics for '{col}'</b>")
    
    display(styled_df)

# Loop through the columns you want to analyze
cols_to_analyze = ['price']
for col in cols_to_analyze:
    if col in plot_df.columns:
        display_side_by_side_numerical_stats(plot_df, col, percentiles)

# %%
# <Student to fill this section and then remove this comment>
target_insights = """

The target variable is the transaction price of the car being sold.
It is provided as a numerical value. No currency/unit is specified,
but value ranges seem to indicate that the prices are likely in
Australian dollars (AUD). It is unclear if data is consistently quoted
inclusive or exclusive of GST (Goods and Services Tax).

The training   dataset contains care with a median price of 19,990 AUD.
The validation dataset contains cars with a median price of 35,990 AUD.
The testing    dataset contains cars with a median price of 52,606 AUD.

The testing dataset contain new and demo cars of much younger age and thus the highest prices, 
followed by the validation set and then the training set.

The car prices across all dataset is positively skewed with a 
long tail of expensive cars (looks like a typical poisson distribution), 
which is common for price data.

The training dataset has outliers to the low and high prices (88 AUD to 1.5m AUD).

It is a limitation of our dataset that training, testing and validation do significantly differ.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='target_insights', value=target_insights)

# %% [markdown]
# To explore the other features of interest again the target variable, we will setup some visualization functions:
#

# %%
import pandas as pd
import numpy as np
import altair as alt

# --- Configuration ---
TARGET_VARIABLE = 'price'

# Developed with Anthropic Claude Opus 4.6 19.03.2026

# We add some filtering to make the plots more meaningful
filtered_plot_df = plot_df.copy()

if 'price' in filtered_plot_df.columns:
    price_mean, price_std = filtered_plot_df['price'].mean(), filtered_plot_df['price'].std()
    filtered_plot_df = filtered_plot_df[filtered_plot_df['price'].between(price_mean - 3*price_std, price_mean + 3*price_std)]

if 'manufacturing_year' in filtered_plot_df.columns:
    year_mean, year_std = filtered_plot_df['manufacturing_year'].mean(), filtered_plot_df['manufacturing_year'].std()
    filtered_plot_df = filtered_plot_df[filtered_plot_df['manufacturing_year'].between(year_mean - 3*year_std, year_mean + 3*year_std)]

# Price vs. Numerical Features
def plot_numerical_vs_target(df, col, target):
    local_df = df.copy()
    title_suffix = ""
    if col == 'fuel_consumption':
        local_df = local_df[local_df[col] > 0]
        title_suffix = " (EVs Excluded)"

    scatter = alt.Chart(local_df).mark_point(size=15, opacity=0.4, filled=True).encode(
        x=alt.X(f'{col}:Q', scale=alt.Scale(zero=False), axis=alt.Axis(format=',d')),
        y=alt.Y(f'{target}:Q', scale=alt.Scale(zero=False), axis=alt.Axis(format=',d')),
        color='Dataset:N',
        tooltip=['Dataset:N', alt.Tooltip(f'{col}:Q', format=',d'), alt.Tooltip(f'{target}:Q', format=',d')]
    )
    
    loess_line = scatter.transform_loess(col, target, groupby=['Dataset']).mark_line(size=3)
    
    return (scatter + loess_line).properties(width=600,
                                            height=400,
                                            title=f"{target.capitalize()} vs. {col.replace('_', ' ').capitalize()} (LOESS Trend){title_suffix}")

# Price vs. Discrete (Categorical/Ordinal)
def plot_discrete_vs_target(df, col, target, training_ref_df, is_ordinal=False):
    temp_df = df.copy()
    plot_col = col

    if not is_ordinal:
        plot_col = 'PlotCategory'
        null_mappings = {'<NA>': 'Missing', 'nan': 'Missing', 'None': 'Missing', 
                         '-': 'Missing', '': 'Missing'}

        temp_df[col] = temp_df[col].astype(str).replace(null_mappings).fillna('Missing')
        train_ref = training_ref_df[col].astype(str).replace(null_mappings).fillna('Missing')

        top_9 = train_ref[train_ref != 'Missing'].value_counts().index.tolist()[:20]
        temp_df[plot_col] = temp_df[col].apply(lambda x: x if x in top_9 or x == 'Missing' else 'Other')

    if is_ordinal:
        valid_vals = temp_df[col].dropna().unique()
        try:
            sort_order = [str(v) for v in sorted(valid_vals, key=float)]
        except:
            sort_order = [str(v) for v in sorted(valid_vals)]
    else:
        # FIX 2: Sort by TRAINING median only
        training_only = temp_df[temp_df['Dataset'] == 'Training']
        median_order = (training_only.groupby(plot_col)[target]
                        .median().sort_values(ascending=True).index.tolist())

        # FIX 1b: Ensure Missing and Other appear in sort order even if
        # they have no training data (append at the end)
        for special in ['Other', 'Missing']:
            if special in temp_df[plot_col].unique() and special not in median_order:
                median_order.append(special)

        sort_order = median_order

    return alt.Chart(temp_df).mark_boxplot(extent=1.0).encode(
        x=alt.X(f'{plot_col}:N',
                title=col.replace('_', ' ').capitalize(),
                sort=sort_order,
                axis=alt.Axis(labelAngle=-45)),
        xOffset='Dataset:N',
        y=alt.Y(f'{target}:Q',
                scale=alt.Scale(zero=False),
                axis=alt.Axis(format=',d', grid=True, tickCount=10)),
        color='Dataset:N'
    ).properties(
        width=600,
        height=400,
        title=f"{target.capitalize()} Distribution by {col.replace('_', ' ').capitalize()} (Sorted by Training Median)"
    )

# Example how to call:

# # Numerical
# for col in numerical_cols:
#     if col in filtered_plot_df.columns and col != TARGET_VARIABLE:
#         display(plot_numerical_vs_target(filtered_plot_df, col, TARGET_VARIABLE))
# 
# # Categorical
# cat_cols_to_plot = categorical_cols + (new_categorical_columns if 'new_categorical_columns' in locals() else [])
# for col in cat_cols_to_plot:
#     if col in filtered_plot_df.columns:
#         display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=False))
# 
# # Ordinal
# ord_cols_to_plot = ordinal_cols + (new_ordinal_columns if 'new_ordinal_columns' in locals() else [])
# for col in ord_cols_to_plot:
#     if col in filtered_plot_df.columns:
#         display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=True))

def analyze_col(col):
    if col not in plot_df.columns:
        print(f"Column '{col}' not found in the dataset.")
        return
    
    print(f"Analyzing column: {col}")
    
    if col in numerical_cols:
        display_side_by_side_numerical_stats(plot_df, col, percentiles)
        display(plot_numerical_vs_target(filtered_plot_df, col, TARGET_VARIABLE))
    elif col in categorical_cols + new_categorical_columns:
        print(plot_df[[col, 'Dataset']].groupby(['Dataset', col]).size().unstack(fill_value=0).T)
        display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=False))
    elif col in ordinal_cols + new_ordinal_columns:
        display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=True))
    else:
        print(f"Column '{col}' is not categorized as numerical, categorical, or ordinal.")


# %%

print(f"Numerical cols: {numerical_cols}")
print(f"Categorical cols: {categorical_cols}")
print(f"Ordinal cols: {ordinal_cols}")
print(f"New categorical cols: {new_categorical_columns}")
print(f"New ordinal cols: {new_ordinal_columns}")

# From plotting all columns against the target variable, we can see that the strongest predictors of price are likely to be: 
#   - manufacturing year: positive correleation
#   - mileage: negative correlation
#   - fuel consumption: u-shaped association
#   - and engine capacity.

# Of the categorical data, the predictors (based on eyeballing it) in descending importance seem to be:
#   - brand
#   - model
#   - seat color
#   - Fuel Type, Body Type, Drive type, State of Sale

# Mostly uncorrelated to sales price seem to be:
#   - Transmission type
#   - Gender of seller
#   - Vehicle color
#   - Street suffix
#   - City of buyer

# Vehicle condition (USED, NEW, DEMO) seems to have a large influence, but is absent from training data

# %% [markdown]
# ### C.2 Explore Feature of Interest `manufacturing_year`

# %%
# <Student to fill this section and then remove this comment>
analyze_col('manufacturing_year')

# %%
# <Student to fill this section and then remove this comment>
feature_1_insights = """

The 'manufacturing_year' is a numerical feature and represents the year in which the car was manufactured. 
It is a numerical feature either rounded or truncated to the nearest year (discretized), which indicates the data has an error of 0.5 or up to 1 year.
The feature is entirely disjunct in values in trianing, validation and testing set, with the training set containing cars manufactured before 2017, 
the validation set containing cars manufactured in 2019 and 2020 and the testing set containing cars manufactured in 2022 and 2023.

The training dataset contains relevant data from the year 2000, but outliers date back to the 1940s.

It appears that our training dataset represents a single year of car sales (likely in 2023), because there is a clear trend that cars manufactured in later 
years are more expensive, which apart from inflation can only be caused by the fact that cars with earlier manufacturing year were older at the time of sale.

In the training dataset, we thus unfortunately do not have any data which tells us what price 3 year old cars have, nor do we have any data on the original
price of the car on first sale.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_1_insights', value=feature_1_insights)

# %% [markdown]
# ### C.3 Explore Feature of Interest `kilometres_driven`
#

# %%
# <Student to fill this section and then remove this comment>
analyze_col('kilometres_driven')

# %%
# <Student to fill this section and then remove this comment>

feature_2_insights = """

The 'kilometres_driven' feature represents the total distance the car has been driven at the time of sale.
It is a numerical feature continuous variable and seems to follow long tail L-shaped decay distribution when plotted against the target variable price.

Mean kilometers driven are 145k, 60k and 5k for the training, validation and testing dataset respectively.

The loess curve of the training dataset shows an average decay of 3000 AUD in price per additional 50k driven up to 150,000km and an additional 1000 AUD decay per 50k kilometers driven after 150,000km (up to 500,000km).

The validation dataset has a marked local minima in price shortly after the 50,000km mark, likely representing corporate (or rental!) cars offloaded after their first lease term.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown]
# ### C.4 Explore Feature of Interest `fuel_consumption`
#
# > You can add more cells in this section

# %%
# <Student to fill this section and then remove this comment>
analyze_col('fuel_consumption')

# %%
# <Student to fill this section and then remove this comment>

feature_3_insights = """
The 'fuel_consumption' feature represents the fuel consumption of the car in liters per 100 kilometers (L/100km).
It is a numerical feature and seems to follow a slightly u-shaped distribution centere at around 7L/100km when plotted against the target variable price,
likely because cars with improved fuel efficiency are likely newer and thus still more expensive, and cars with higher fuel consumption are likely 
heavier luxury, sports or utility vehicles.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_3_insights', value=feature_3_insights)

# %% [markdown]
# ### C.n Explore Feature of Interest `vehicle_brand`
#

# %%
analyze_col('vehicle_brand')

# %%
# <Student to fill this section and then remove this comment>

feature_n_insights = """
The 'vehicle_brand' feature represents the brand of the car, such as Toyota, Ford, BMW, etc. It is a categorical feature.

In total 76 different brands are represented in all dataset, but many brands only with a small number of vehicles.

There seems to be a correlation of of luxury brands such as Mercedes, BMW, Audi, Landrover with higher prices.
"""

# %%
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_n_insights', value=feature_n_insights)

# %% [markdown]
# ### C.n Explore Feature of Interest `vehicle_brand`
#

# %%
# I also explored all other features in the dataset and as described above, many contain relevant correlations to the target variable price.

# The following of which we haven't looked at so far:

# Numerical:
#   - engine capacity.

# Of the categorical data, the predictors (based on eyeballing it) in descending importance seem to be:
#   - model
#   - seat color
#   - Fuel Type, Body Type, Drive type, State of Sale

analyze_col('seat_color')

# %% [markdown]
#

# %%
# I was surprised to find 10,000 km in this column for the testing set. What is going on?

for v in testing_df['vehicle_colour'].value_counts().index:
    print(f"{v} - Value count: {testing_df[testing_df['vehicle_colour'] == v].shape[0]}")

# %%
# <Student to fill this section and then remove this comment>

feature_n_insights = """
The 'seat color' looked like a promising addition to evaluate price correlations (e.g. leather signalling higher price), but unfortunately it turned out (see above) that the 
testing dataset has warranty information (5 years / unlimited km mixed into the data).
"""

# %% [markdown]
# ## C. Explore All features for completeness
#

# %%
# Numerical
for col in numerical_cols:
    if col in filtered_plot_df.columns and col != TARGET_VARIABLE:
        display(plot_numerical_vs_target(filtered_plot_df, col, TARGET_VARIABLE))

# Categorical
cat_cols_to_plot = categorical_cols + (new_categorical_columns if 'new_categorical_columns' in locals() else [])
for col in cat_cols_to_plot:
    if col in filtered_plot_df.columns:
        display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=False))

# Ordinal
ord_cols_to_plot = ordinal_cols + (new_ordinal_columns if 'new_ordinal_columns' in locals() else [])
for col in ord_cols_to_plot:
    if col in filtered_plot_df.columns:
        display(plot_discrete_vs_target(filtered_plot_df, col, TARGET_VARIABLE, training_df_cleaned, is_ordinal=True))

# %% [markdown]
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

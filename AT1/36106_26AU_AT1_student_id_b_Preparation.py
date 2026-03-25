# ---
# jupyter:
#   jupytext:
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

# %% [markdown] cell_id="313b046069dd4c66a1bd845188553e29" deepnote_block_group="bc091bd84f7e495aa44ed734b186553c" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Preparation Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Preparation Notebook**
#
#

# %% [markdown] cell_id="3019e1ba9c89418088b129e7dd3c1689" deepnote_block_group="44da325b20924546840d7456d3e7c345" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="5c65964e83224610a9102ee558980cb7" deepnote_block_group="9dcff07d80d84fc6aea7fb6f51d7df6e" deepnote_cell_type="code" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" id="S8jFaNXqvV5W"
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

# %% [markdown] cell_id="b58991bcc89d40b5b6988c892c4e08f0" deepnote_block_group="8c391cc5f58c4ebf91ca41b2072bd0cb" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information" id="ujC3TjlB7-EZ"
# ---
# ## Student Information

# %% cell_id="b7f94d4f073343d3bfcc06e582b6df0d" deepnote_block_group="326ae8325dc44802919ab69b37b7cad9" deepnote_cell_type="code" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" id="dug0CHu27_wW"
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="d062fe1e67c34ba3bea9403ea204e6ad" deepnote_block_group="d0918728417243e9b0e2b292ae402392" deepnote_cell_type="code" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" id="SeSMrvjD8AIX"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="2c7e59f55c614e57864b267a132c3a5d" deepnote_block_group="726a031056d34f4e9e947baf932f5317" deepnote_cell_type="code" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" id="Utiw0TD68JjD"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="1b81d11805e8419aa7457d24359cc438" deepnote_block_group="5b7ac09dd190400487f7cb2c6c420b09" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="sO3Cb4F0DrGN"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="2377c9810ebd49b6948252bf65d4e38a" deepnote_block_group="bb4cecbd392f4bbbb59197a257a24a43" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="083dfbe0ccbf4872b9d33405b89455df" deepnote_block_group="728674238361498683e47e9b024c7701" deepnote_cell_type="code" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" id="D79tb2V-lVpJ"
# <Student to fill this section and then remove this comment>

# %% [markdown] cell_id="62ef6597df444ce0aecf7e0cd97b663b" deepnote_block_group="e9e8ac4c733a4579b4e27443e2504ac6" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="070e1ba6cde9482e86286dc13398e3c6" deepnote_block_group="a91f37e7fa5241a5ad90bf3e424f6cde" deepnote_cell_type="code" deepnote_sorting_key="11" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nimport pandas as pd\nimport altair as alt" id="GBEAwdncnlAx"
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown] cell_id="2c48c362b127403eadb7b557c8a3fd9b" deepnote_block_group="6369d02bb09342d19b1f99e2d1539d41" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Feature Selection\n" id="_NCwQQFkU3v5"
# ---
# ## A. Feature Selection
#

# %% cell_id="fd5ad5179dbf488da520f450c5833ee5" deepnote_block_group="c089df79ddbb40e4bb2e21fb1d01e766" deepnote_cell_type="code" deepnote_sorting_key="13" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load training data\ntry:\n  training_df = pd.read_csv(at.folder_path / \"vehicles_price_training.csv\")\n  validation_df = pd.read_csv(at.folder_path / \"vehicles_price_validation.csv\")\n  testing_df = pd.read_csv(at.folder_path / \"vehicles_price_testing.csv\")\nexcept Exception as e:\n  print(e)" id="FW-0VWj8304m"
# DO NOT MODIFY THE CODE IN THIS CELL
# Load training data
try:
  training_df = pd.read_csv(at.folder_path / "vehicles_price_training.csv")
  validation_df = pd.read_csv(at.folder_path / "vehicles_price_validation.csv")
  testing_df = pd.read_csv(at.folder_path / "vehicles_price_testing.csv")
except Exception as e:
  print(e)

# %% [markdown] cell_id="7db34a496726484a893b16cadb18a549" deepnote_block_group="a67ba0a3aa424738b679641730688b94" deepnote_cell_type="markdown" deepnote_sorting_key="14" deepnote_source="### A.1 Approach 1" id="E18dcL6C3O-4"
# ### A.1 Approach 1

# %% cell_id="d7dc6b352b35499dbf8586191a49cff1" deepnote_block_group="2eee41c4254b4f9e8369b572f2bad69d" deepnote_cell_type="code" deepnote_sorting_key="15" deepnote_source="# <Student to fill this section and then remove this comment>" id="SiroVmhn9_HP"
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


# %% cell_id="7b6e7e329ff5438490337ff64ae76bc5" deepnote_block_group="861464204494414e8990cd65670ea5cd" deepnote_cell_type="code" deepnote_sorting_key="16" deepnote_source="" id="ynIRSpW6KoH7"

# %% cell_id="2fe462490d15482897a85dcd23feef17" deepnote_block_group="2e35243b62954e009df07be33e48b4d9" deepnote_cell_type="code" deepnote_sorting_key="17" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_selection_1_insights = \"\"\"\nprovide an explanation on why you use this approach for feature selection and describe its results\n\"\"\"" id="poQf_avFPHiu"
# <Student to fill this section and then remove this comment>
feature_selection_1_insights = """
As the first approach I used domain knowledge to separate features into numerical, categorical, ordinal and other columns based on my expectation what relevance the data would have.

I used this approach as a starting point to explore each variable and investigate whether the features really contain the data I was expecting.

As described in the EDA section, I found various issues with the data, which led me to cleaning and separation steps. For instance, I split vehicle_color into an actual vehicle_color 
and seat color, because both information were contained in the same feature.

My idea was that all these features selected to be plausibel and containing clean data in the training set would be relevant for training the model.
"""

# %% cell_id="529a76efae914f5d9ba7d1fb222c4afd" deepnote_block_group="117f73582ebd425d8bb8fb01dd2a052f" deepnote_cell_type="code" deepnote_sorting_key="18" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_1_insights', value=feature_selection_1_insights)" id="7JRXCIVFPHlL"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_1_insights', value=feature_selection_1_insights)

# %% [markdown] cell_id="a525c1b15ee243dc96051882ce8f9205" deepnote_block_group="de1af6defab845939cc0b46e1094321a" deepnote_cell_type="markdown" deepnote_sorting_key="19" deepnote_source="### A.2 Approach 2" id="m0WdHbsf3vTm"
# ### A.2 Approach 2 - Visual Exploration of Features
#

# %% cell_id="2a64f912e054461895c8f50bf6b016ea" deepnote_block_group="b9317ff5dc5b47dfb86ebdc180908d75" deepnote_cell_type="code" deepnote_sorting_key="21" deepnote_source="" id="GE157K3nK4dc"
numerical_cols_with_correlation_to_price = numerical_cols

categorical_cols_with_clear_correlation_to_price = ['vehicle_brand', 'model_name', 'seat_color', 'fuel_type', 'body_type', 'drive_type', 'state']

ordinal_cols_with_correlation_to_price = []


# %% cell_id="ee7f8cdd4efb46bc8a803b53b776e8cd" deepnote_block_group="3baef5d324e34275a12d74bed176ac88" deepnote_cell_type="code" deepnote_sorting_key="22" deepnote_source="# <Student to fill this section>\nfeature_selection_2_insights = \"\"\"\nprovide an explanation on why you use this approach for feature selection and describe its results\n\"\"\"" id="ZETRSFpiPlYL"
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

# %% cell_id="135df545f22241888edc33ac0f77c4f6" deepnote_block_group="687f8fb658904cfa86d01a66f299ae5c" deepnote_cell_type="code" deepnote_sorting_key="23" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_2_insights', value=feature_selection_2_insights)" id="TYTclH9HPlda"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_2_insights', value=feature_selection_2_insights)

# %% [markdown] cell_id="cdb102973a3b4365bf14231cd3611782" deepnote_block_group="35a2585c917648b8b519b2db5a14ce9e" deepnote_cell_type="markdown" deepnote_sorting_key="24" deepnote_source="### A.n Approach \"\\<describe_approach_here\\>\"\n\n> You can add more cells related to other approaches in this section" id="x0E3hYLwK-PQ"
# ### A.n Approach "Verification of Data Completeness"
#
# As a last step, I checked if the selected features are also present and viable in the testing and validation set. I found that the seat color information was damaged in the testing dataset. I don't know if I can deal with that, so I removed the column.

# %% cell_id="0a869a7a43ab4fcfb7740ff5ea8033d0" deepnote_block_group="3f2d8ddfdecc4da1a36455523d137de3" deepnote_cell_type="code" deepnote_sorting_key="25" deepnote_source="# <Student to fill this section and then remove this comment>" id="S54DYl_fK7_5"
# <Student to fill this section and then remove this comment>

# %% cell_id="18b220d0a2594a1a9ff7458b527ed903" deepnote_block_group="4a61b94cf7554e0ab03690561f0e5b4d" deepnote_cell_type="code" deepnote_sorting_key="26" deepnote_source="" id="DwaOOhlz_mnJ"
numerical_cols_with_data_completness = numerical_cols_with_correlation_to_price

categorical_cols_with_data_completeness = categorical_cols_with_clear_correlation_to_price.copy()
categorical_cols_with_data_completeness.remove('seat_color') # Seat color is damaged in testing dataset, so I remove it from the list of features with data completeness

ordinal_cols_with_correlation_to_price = []

# %% cell_id="4884f523c49b46bb94f9f1ac5344dcfd" deepnote_block_group="f572637f5383478e9674050906b0d10f" deepnote_cell_type="code" deepnote_sorting_key="27" deepnote_source="# <Student to fill this section>\nfeature_selection_n_insights = \"\"\"\nprovide an explanation on why you use this approach for feature selection and describe its results\n\"\"\"" id="xJ6-jVSE_mxf"
# <Student to fill this section>
feature_selection_n_insights = """
As a last step, I checked if the selected features are also present and viable in the testing and validation set. 
I found that the seat color information was damaged in the testing dataset. I don't know if I can deal with that, so I removed the column.
Similarly, vehicle condition (USED, NEW, DEMO) would have likely helped a lot, but it isn't present in training, so we can't use this factor.

"""

# %% cell_id="246cb2d7e098419bb529e005e589434d" deepnote_block_group="32f8e1bb732749bf97935c93ef3811d9" deepnote_cell_type="code" deepnote_sorting_key="28" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_n_insights', value=feature_selection_n_insights)" id="luP391ln_nGt"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_n_insights', value=feature_selection_n_insights)

# %% [markdown] cell_id="a7b5aa7743e9441085e694fc481efe3e" deepnote_block_group="a52cf48a24c54aa0ad9ede8464242e36" deepnote_cell_type="markdown" deepnote_sorting_key="29" deepnote_source="### A.z Final Selection of Features" id="j5bbQlUn3635"
# ### A.z Final Selection of Features

# %% cell_id="8812163541c24212bb6b6d1149c1c2ee" deepnote_block_group="abddbeb556414f92b412a00196e0ceb6" deepnote_cell_type="code" deepnote_sorting_key="30" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeatures_list = []" id="zfC-DLKv4AuM"
# <Student to fill this section and then remove this comment>

features_list = numerical_cols_with_correlation_to_price + categorical_cols_with_data_completeness + ordinal_cols_with_correlation_to_price

# %% cell_id="251add25af404f39b42baf33a1b46f4a" deepnote_block_group="b2d1deee8dc34288b81b238324e957ee" deepnote_cell_type="code" deepnote_sorting_key="32" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_selection_explanations = \"\"\"\nprovide a quick explanation on the features selected\n\"\"\"" id="wRkiZf4sPsxj"
# <Student to fill this section and then remove this comment>
feature_selection_explanations = """
The final list of features have good correlation with price, make sense from a logical perspective and are present in all datasets.
"""

# %% cell_id="b9728d4f478c4a4eae231857eecb697e" deepnote_block_group="c8815c66c1b648cd9ddb8b443416f998" deepnote_cell_type="code" deepnote_sorting_key="33" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_explanations', value=feature_selection_explanations)" id="EcG8s40PPs3n"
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

# %% [markdown] cell_id="f7b764124530493ba841df1092f7d988" deepnote_block_group="94df0aff3b57403fa0ce0e26f5152814" deepnote_cell_type="markdown" deepnote_sorting_key="34" deepnote_source="---\n## B. Data Cleaning" id="ErH_bh604mOe"
# ---
# ## B. Data Cleaning

# %% cell_id="91f1642fe1094c2eb8884155f58a20b2" deepnote_block_group="116a8165c05c442b8d8e3162b8015442" deepnote_cell_type="code" deepnote_sorting_key="35" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Create copy of datasets\ntry:\n  training_df_clean = training_df[features_list].copy()\n  validation_df_clean = validation_df[features_list].copy()\n  testing_df_clean = testing_df[features_list].copy()\nexcept Exception as e:\n  print(e)" id="HrXR7NCLtwxB"
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets
try:
  training_df_clean = training_df[features_list].copy()
  validation_df_clean = validation_df[features_list].copy()
  testing_df_clean = testing_df[features_list].copy()
except Exception as e:
  print(e)

# %% [markdown] cell_id="52f19a57a2cb4c18b3f0ba18be07044f" deepnote_block_group="5a9b5f6e20074948ae121d838ae44de9" deepnote_cell_type="markdown" deepnote_sorting_key="36" deepnote_source="### B.1 Fixing \"\\<describe_issue_here\\>\"" id="bII_PglX5E-r"
# ### B.1 Fixing "\<describe_issue_here\>"

# %% cell_id="916fe14105d94a0bad33719509cc00d8" deepnote_block_group="764af837942b430e9bcd97578a8e4449" deepnote_cell_type="code" deepnote_sorting_key="37" deepnote_source="# <Student to fill this section and then remove this comment>" id="iaR8p5n8hez4"
# <Student to fill this section and then remove this comment>

# %% cell_id="f1e3b3182b34443fb2fb6266989c2df1" deepnote_block_group="1ac5ede59ba9446fb842c7f4364491f3" deepnote_cell_type="code" deepnote_sorting_key="38" deepnote_source="" id="MP7lpNL0LZBD"

# %% cell_id="d10d0c87433f4797908af3d864382c9d" deepnote_block_group="93710e3f32d147239a0933d062242446" deepnote_cell_type="code" deepnote_sorting_key="39" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_cleaning_1_explanations = \"\"\"\nProvide some explanations on why you believe it is important to fix this issue and its impacts\n\"\"\"" id="dNo--8IgPzhl"
# <Student to fill this section and then remove this comment>
data_cleaning_1_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %% cell_id="b4e5b09ccbcf42ebaa195a4cce8e28f0" deepnote_block_group="54da2336dea04ff9b17949e0e078bf35" deepnote_cell_type="code" deepnote_sorting_key="40" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_cleaning_1_explanations', value=data_cleaning_1_explanations)" id="cz_yVvA-Pzkz"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_1_explanations', value=data_cleaning_1_explanations)

# %% [markdown] cell_id="e630be2794a1469d9169d2193f22c893" deepnote_block_group="cc6b28c6c1b14d288e7633b25f6f1ba4" deepnote_cell_type="markdown" deepnote_sorting_key="41" deepnote_source="### B.2 Fixing \"\\<describe_issue_here\\>\"" id="wRJ6Ql1F5ODe"
# ### B.2 Fixing "\<describe_issue_here\>"

# %% cell_id="ff737fe5d26344f4a1d94c25c64c42c4" deepnote_block_group="66d6a1d63fdb44dc80ad8be2a33765a3" deepnote_cell_type="code" deepnote_sorting_key="42" deepnote_source="# <Student to fill this section and then remove this comment>" id="DsTzKV3bhez4"
# <Student to fill this section and then remove this comment>

# %% cell_id="f9f9d56338da4f65ac5021c70306ea8b" deepnote_block_group="5dca90226c754385ba8a12c5e552310a" deepnote_cell_type="code" deepnote_sorting_key="43" deepnote_source="" id="LZwEVfkqLcwe"

# %% cell_id="2a37d40f0cc4406eb79a0f095b121c71" deepnote_block_group="c535babfa5604316b06f3b3a2e5d19fb" deepnote_cell_type="code" deepnote_sorting_key="44" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_cleaning_2_explanations = \"\"\"\nProvide some explanations on why you believe it is important to fix this issue and its impacts\n\"\"\"" id="zbp9FGOPP7UI"
# <Student to fill this section and then remove this comment>
data_cleaning_2_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %% cell_id="0693ed3719c04050b9bd97d3b246ead7" deepnote_block_group="b6200b15fa55428e8de463d48a07f9ce" deepnote_cell_type="code" deepnote_sorting_key="45" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_cleaning_2_explanations', value=data_cleaning_2_explanations)" id="51A_eWA0P7W5"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_2_explanations', value=data_cleaning_2_explanations)

# %% [markdown] cell_id="644cfca3da764c1aa0bedf8b994e958f" deepnote_block_group="09eb2fc4498a4d09bab0a4f38b6afddc" deepnote_cell_type="markdown" deepnote_sorting_key="46" deepnote_source="### B.3 Fixing \"\\<describe_issue_here\\>\"" id="qhu0LRMi5PgV"
# ### B.3 Fixing "\<describe_issue_here\>"

# %% cell_id="b98330dd58774c1fb8c2df1d5195a67d" deepnote_block_group="394959aa9c61441c8350cd51df39c25a" deepnote_cell_type="code" deepnote_sorting_key="47" deepnote_source="# <Student to fill this section and then remove this comment>" id="eJh1KWoF5Qze"
# <Student to fill this section and then remove this comment>

# %% cell_id="ac9573176a9b48e59b3ff57fa2501b13" deepnote_block_group="551202292bdc478cb305db686e67fe19" deepnote_cell_type="code" deepnote_sorting_key="48" deepnote_source="" id="dMKB2aKLLhEk"

# %% cell_id="c6f2d3986e304a85965d98b62ad591fa" deepnote_block_group="3835a7ab0d5c412d86ca7c22ee25031a" deepnote_cell_type="code" deepnote_sorting_key="49" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_cleaning_3_explanations = \"\"\"\nProvide some explanations on why you believe it is important to fix this issue and its impacts\n\"\"\"" id="HHPbgT_PP_5h"
# <Student to fill this section and then remove this comment>
data_cleaning_3_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %% cell_id="112b520fba004bbfbbdd82ef45c4076a" deepnote_block_group="11a57edbe7944ab2a2d13b5c28d23f9b" deepnote_cell_type="code" deepnote_sorting_key="50" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_cleaning_3_explanations', value=data_cleaning_3_explanations)" id="Pr9WS8jbP__p"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_3_explanations', value=data_cleaning_3_explanations)

# %% [markdown] cell_id="0f4421ed00344afab3eaca6c37da7261" deepnote_block_group="a320962952ac48c7bb2b13fce83ff44c" deepnote_cell_type="markdown" deepnote_sorting_key="51" deepnote_source="### B.n Fixing \"\\<describe_issue_here\\>\"\n\n> You can add more cells related to other issues in this section" id="VrxmkcJNLiFs"
# ### B.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to other issues in this section

# %% cell_id="fe01746ec9f1467c8535e26ede264a8f" deepnote_block_group="bd7d8b47ac134c06b217f9d26f528f4e" deepnote_cell_type="code" deepnote_sorting_key="52" deepnote_source="# <Student to fill this section and then remove this comment>" id="WIL-U_qlLiMJ"
# <Student to fill this section and then remove this comment>

# %% cell_id="21e50124be0c4af7bea4c0512a5dc703" deepnote_block_group="f84bc9411a114129bdad1c91019b8716" deepnote_cell_type="code" deepnote_sorting_key="53" deepnote_source="" id="85n-2YC-_c2n"

# %% cell_id="e20714acdfde4bbe9775ff7d90ec879f" deepnote_block_group="b05fdb8f63574f63b271e62eccbf951a" deepnote_cell_type="code" deepnote_sorting_key="54" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_cleaning_n_explanations = \"\"\"\nProvide some explanations on why you believe it is important to fix this issue and its impacts\n\"\"\"" id="octqRnEF_dAo"
# <Student to fill this section and then remove this comment>
data_cleaning_n_explanations = """
Provide some explanations on why you believe it is important to fix this issue and its impacts
"""

# %% cell_id="9fd38614d2ea41e6af417a041d478907" deepnote_block_group="6f7597640a9f4ec1842fe346804043f6" deepnote_cell_type="code" deepnote_sorting_key="55" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_cleaning_n_explanations', value=data_cleaning_n_explanations)" id="WEy5hyRy_dQe"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_cleaning_n_explanations', value=data_cleaning_n_explanations)

# %% [markdown] cell_id="15a8e10142ba4735a2fa8f470ae081ca" deepnote_block_group="b4a1cc1030334ce4b9cc0bec550de8a6" deepnote_cell_type="markdown" deepnote_sorting_key="56" deepnote_source="---\n## C. Feature Engineering" id="Z9jsWz-z5-XS"
# ---
# ## C. Feature Engineering

# %% cell_id="802ad5f454034934af14591028318da4" deepnote_block_group="74069d41fc8c4dbbad33487f7740e2f0" deepnote_cell_type="code" deepnote_sorting_key="57" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Create copy of datasets\n\ntry:\n  training_df_eng = training_df_clean.copy()\n  validation_df_eng = validation_df_clean.copy()\n  testing_df_eng = testing_df_clean.copy()\nexcept Exception as e:\n  print(e)" id="viLWliu76Fm6"
# DO NOT MODIFY THE CODE IN THIS CELL
# Create copy of datasets

try:
  training_df_eng = training_df_clean.copy()
  validation_df_eng = validation_df_clean.copy()
  testing_df_eng = testing_df_clean.copy()
except Exception as e:
  print(e)

# %% [markdown] cell_id="1ed7da0889ef4f3f95a2e010066b8573" deepnote_block_group="4dd6ce3ef1f44a2c88d4429693aae462" deepnote_cell_type="markdown" deepnote_sorting_key="58" deepnote_source="### C.1 New Feature \"\\<put_name_here\\>\"\n\n" id="imwl7ISs6O0t"
# ### C.1 New Feature "Age at sale"
#
#

# %% cell_id="565443e29a0044a68da55e7a7d34078a" deepnote_block_group="39fc3d3615774b1e9f9556037251ee44" deepnote_cell_type="code" deepnote_sorting_key="59" deepnote_source="# <Student to fill this section and then remove this comment>" id="t5RVBQKW6mJj"
training_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - training_df_eng['manufacturing_year']
validation_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - validation_df_eng['manufacturing_year']
testing_df_eng['age_at_sale'] = training_df_eng['manufacturing_year'].max() - testing_df_eng['manufacturing_year']

# Remove all cars older than 7 years because our business objective is to predict the price of cars after 3 years.
training_df_eng = training_df_eng[training_df_eng['age_at_sale'] <= 7]
validation_df_eng = validation_df_eng[validation_df_eng['age_at_sale'] <= 7]
testing_df_eng = testing_df_eng[testing_df_eng['age_at_sale'] <= 7]

features_list.append('age_at_sale')
features_list.remove('manufacturing_year') # Remove manufacturing year since age at sale is more relevant for our business objective and has better data quality in the testing dataset than manufacturing year


# %% cell_id="6c4c67c34c6d46058b38815f9b49d34a" deepnote_block_group="e73511ccf0ff42a69d1af1be542675bc" deepnote_cell_type="code" deepnote_sorting_key="60" deepnote_source="" id="F1u712T5Lr04"

# %% cell_id="442cd0e50a5e45a393aaf50013e626f5" deepnote_block_group="f59175c249e247ee9a9ce1c6909dc1a5" deepnote_cell_type="code" deepnote_sorting_key="61" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_engineering_1_explanations = \"\"\"\nProvide some explanations on why you believe it is important to create this feature and its impacts\n\"\"\"" id="M-kYSZDfQFks"
# <Student to fill this section and then remove this comment>
feature_engineering_1_explanations = """
I rescaled the manufacturing year feature into an age at sale feature and removed all cars older than 7 years because our business objective is to predict the price of cars after 3 years.
"""

# %% cell_id="a80e232207c94a33aa3256dd51c46f8a" deepnote_block_group="1b3ac9a6e4bc446a8035708792af14f0" deepnote_cell_type="code" deepnote_sorting_key="62" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)" id="25d_SMvaQFr1"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_1_explanations', value=feature_engineering_1_explanations)

# %% [markdown] cell_id="06acaaecc91840eab81bfff67e50f1d0" deepnote_block_group="666b89cac05c402b938e015144663f57" deepnote_cell_type="markdown" deepnote_sorting_key="63" deepnote_source="### C.3 New Feature \"\\<put_name_here\\>\"\n\n" id="jYxCnW3C6zJj"
# ### C.3 New Feature "Reduce number of categories"
#
#
#
#
#

# %% cell_id="65c46dde288349259656330bce2ef15a" deepnote_block_group="e566e5a8dd9144be93d7acd25db66036" deepnote_cell_type="code" deepnote_sorting_key="64" deepnote_source="# <Student to fill this section and then remove this comment>" id="y03X8eeW6zbL"

for col in categorical_cols_with_data_completeness:

    counts = training_df_eng[col].value_counts(normalize=True).cumsum()
    keep_categories = counts[counts <= 0.80].index

    print(f"{col}: keeping {len(keep_categories)} categories, "
          f"collapsing {training_df_eng[col].nunique() - len(keep_categories)} into 'Other'")

    # Apply consistently across all splits
    for df in [training_df_eng, validation_df_eng, testing_df_eng]:
        df[col] = df[col].where(df[col].isin(keep_categories), other='Other')


# %% cell_id="610f58eba5374520af59a0aae22c3fc1" deepnote_block_group="5592f2a3c60842aa9ad84e4eca909fbf" deepnote_cell_type="code" deepnote_sorting_key="65" deepnote_source="" id="HcSkZYwbLuqy"

# %% cell_id="b952cbd850f140b2ba4a3451e51beeb0" deepnote_block_group="d524cb9e24fe42cb97f39a9292330c6c" deepnote_cell_type="code" deepnote_sorting_key="66" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_engineering_2_explanations = \"\"\"\nProvide some explanations on why you believe it is important to create this feature and its impacts\n\"\"\"" id="UVtR91G3QLVk"
# <Student to fill this section and then remove this comment>
feature_engineering_2_explanations = """
For all categorical features we don't know if the testing and validation data set will contain other values, we must will put 20% of categories into an "other" category.

If we don't do this, and there are new car brands, car models, seat colors, the model won't know how to predict. We will use the smallest categories for this.

"""

# %% cell_id="05f57a5a2ca54aedb0895ad9371ebb30" deepnote_block_group="09cde0815cb04b7b98f8510a387805ab" deepnote_cell_type="code" deepnote_sorting_key="67" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_engineering_2_explanations', value=feature_engineering_2_explanations)" id="PMH2cyXzQLYr"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_2_explanations', value=feature_engineering_2_explanations)

# %% [markdown] cell_id="ca584203f7244042895a748209c954f0" deepnote_block_group="0ba96f4e39a84da7af51aad9e29df15e" deepnote_cell_type="markdown" deepnote_sorting_key="68" deepnote_source="### C.4 New Feature \"\\<put_name_here\\>\"\n\n" id="gWF4jvXb62kU"
# ### C.4 New Feature "\<put_name_here\>"
#
#

# %% cell_id="a6397c7cf0564ffcbb917e321c53eb16" deepnote_block_group="be816e417ea247b8908f038874dac4d8" deepnote_cell_type="code" deepnote_sorting_key="69" deepnote_source="# <Student to fill this section and then remove this comment>" id="dfXFMHqw62r4"
# <Student to fill this section and then remove this comment>

# %% cell_id="cdfbe980d4374c77ac51e6ae73d68282" deepnote_block_group="eb94ced858cb4b349ed652b6cb96dd03" deepnote_cell_type="code" deepnote_sorting_key="70" deepnote_source="" id="9iuqF2MBLwKN"

# %% cell_id="ee48a8dee6144b4a829d0cbed9ccedf6" deepnote_block_group="e810579426034be6a7b944470c96360c" deepnote_cell_type="code" deepnote_sorting_key="71" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_engineering_3_explanations = \"\"\"\nProvide some explanations on why you believe it is important to create this feature and its impacts\n\"\"\"" id="ai9-L0dnQPvV"
# <Student to fill this section and then remove this comment>
feature_engineering_3_explanations = """
Provide some explanations on why you believe it is important to create this feature and its impacts
"""

# %% cell_id="53d6016e26404fee830223659da8b5a4" deepnote_block_group="5044f46ea7754304974700fa63f2524c" deepnote_cell_type="code" deepnote_sorting_key="72" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_engineering_3_explanations', value=feature_engineering_3_explanations)" id="okaLOh0SQP1V"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_3_explanations', value=feature_engineering_3_explanations)

# %% [markdown] cell_id="57a3f17060154b3bafb2601cb7a81fb4" deepnote_block_group="aa05ce263ef048b68135a98fb97c7dac" deepnote_cell_type="markdown" deepnote_sorting_key="73" deepnote_source="### C.n Fixing \"\\<describe_issue_here\\>\"\n\n> You can add more cells related to new features in this section" id="l9Eh63GQLw4Y"
# ### C.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to new features in this section

# %% cell_id="c6baa36001d5452693aed63a157ff514" deepnote_block_group="d0d966b787e949338358efc3628b9074" deepnote_cell_type="code" deepnote_sorting_key="74" deepnote_source="# <Student to fill this section and then remove this comment>" id="SZjz6x6vLw-1"
# <Student to fill this section and then remove this comment>

# We must drop all rows with missing target variable (price) in the datasets
training_df_eng = training_df_eng.dropna(subset=['price'])
validation_df_eng = validation_df_eng.dropna(subset=['price'])
testing_df_eng = testing_df_eng.dropna(subset=['price'])


# %% cell_id="45274f002409433a9f6d498bf57267b9" deepnote_block_group="e3c58bbaf74f43a7b441af9a5640bdbc" deepnote_cell_type="code" deepnote_sorting_key="75" deepnote_source="" id="8GTtThsR_Nhg"

# %% cell_id="10a7e425cd884bf0a6b6cbcf81777385" deepnote_block_group="a9674ce8073c4145a04d9ce810ae6ae2" deepnote_cell_type="code" deepnote_sorting_key="76" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_engineering_n_explanations = \"\"\"\nProvide some explanations on why you believe it is important to create this feature and its impacts\n\"\"\"" id="GCgD5TwA_NrH"
# <Student to fill this section and then remove this comment>
feature_engineering_n_explanations = """
Provide some explanations on why you believe it is important to create this feature and its impacts
"""

# %% cell_id="2debc39e55b14b8193f6b56897684389" deepnote_block_group="832267f1920a4d9099cbe74946832ac0" deepnote_cell_type="code" deepnote_sorting_key="77" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_engineering_n_explanations', value=feature_engineering_n_explanations)" id="q-H6x7Tf_N0G"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_engineering_n_explanations', value=feature_engineering_n_explanations)

# %% [markdown] cell_id="183f4331207f45da840207b6b0c5b86f" deepnote_block_group="b5dd85e057574c49aab89c0775567efb" deepnote_cell_type="markdown" deepnote_sorting_key="78" deepnote_source="---\n## D. Data Preparation for Modeling" id="N0S5LSAcjkvP"
# ---
# ## D. Data Preparation for Modeling

# %%
target_name = 'price'

# %% cell_id="3c445671918e4ee9995aa64ebe37c5a5" deepnote_block_group="7910d53da94f46bd85ddc916140965e1" deepnote_cell_type="code" deepnote_sorting_key="79" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Create copy of datasets\n\ntry:\n  X_train = training_df_eng.copy()\n  X_val = validation_df_eng.copy()\n  X_test = testing_df_eng.copy()\n\n  y_train = X_train.pop(target_name)\n  y_val = X_val.pop(target_name)\n  y_test = X_test.pop(target_name)\nexcept Exception as e:\n  print(e)" id="O35HkNkhdbu0"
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

# %% [markdown] cell_id="fadb61c0749b494e93a0d4e05cd5fc9e" deepnote_block_group="a25f54833fdb404d974acee59c92fa08" deepnote_cell_type="markdown" deepnote_sorting_key="80" deepnote_source="### D.1 Data Transformation <put_name_here>\n" id="RKqt6BN6csNC"
# ### D.1 Data Transformation One Hot Encoding of all categorical features
#

# %% cell_id="72231a383ad14ae38a46c0a909c0be0d" deepnote_block_group="ef18b0570a9c4a409376cd3c90d35d8b" deepnote_cell_type="code" deepnote_sorting_key="81" deepnote_source="# <Student to fill this section and then remove this comment>" id="7PnGwsy2hez4"
# One-hot encode all splits
X_train = pd.get_dummies(X_train, columns=categorical_cols_with_data_completeness)
X_val = pd.get_dummies(X_val, columns=categorical_cols_with_data_completeness)
X_test = pd.get_dummies(X_test, columns=categorical_cols_with_data_completeness)

# Force validation and test to have the same columns as training
X_val = X_val.reindex(columns=X_train.columns, fill_value=0)
X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

print("New column names: ", X_train.columns.tolist())

# %% cell_id="ce44dbac0cc84d4c95a7780db286c383" deepnote_block_group="591f32dae84f4e769061764a86a010fe" deepnote_cell_type="code" deepnote_sorting_key="82" deepnote_source="" id="v1itdkBNL7f2"

# %% cell_id="3632edca51e84decb601339aed21454d" deepnote_block_group="a3a804d443aa4549804278f5c61d38a0" deepnote_cell_type="code" deepnote_sorting_key="83" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_transformation_1_explanations = \"\"\"\nProvide some explanations on why you believe it is important to perform this data transformation and its impacts\n\"\"\"" id="or7RgXjwQaAo"
# <Student to fill this section and then remove this comment>
data_transformation_1_explanations = """
Regression models cannot accept categorical features directly, we must turn them into numbers. We must not use label encoding because that would imply an order in the categories which doesn't exist. One-hot encoding is a common approach to encode categorical variables without implying any order.
"""

# %% cell_id="3db49b77056641599826398e2b9c4e26" deepnote_block_group="5bb31eba0ec54984b605ecd746edaf65" deepnote_cell_type="code" deepnote_sorting_key="84" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_transformation_1_explanations', value=data_transformation_1_explanations)" id="f7EzJD6JQaF8"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_1_explanations', value=data_transformation_1_explanations)

# %% [markdown] cell_id="927c89410ac34d0d9c10411842a1a7c1" deepnote_block_group="d5dd6cee9c9e490fafda418151d4ffa8" deepnote_cell_type="markdown" deepnote_sorting_key="85" deepnote_source="### D.2 Data Transformation <put_name_here>" id="Nl12P1VIdFGy"
# ### D.2 Data Transformation scaling of all numerical features

# %% cell_id="0fb8eb622deb444bac9157ebc22fc6fd" deepnote_block_group="629d3b3550904ca992def3d0f2e05a1c" deepnote_cell_type="code" deepnote_sorting_key="86" deepnote_source="# <Student to fill this section>" id="4LLUCGNPQhO3"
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


# %% cell_id="51adf780e991449793c29c99e0062108" deepnote_block_group="a8aa615992624ecf8b8445de51f861b7" deepnote_cell_type="code" deepnote_sorting_key="87" deepnote_source="" id="0FVb16jUL-Hu"

# %% cell_id="35120273fa424f16af38c0a59aa7b514" deepnote_block_group="72c7f5b3bebe4540831ee1d976a105ee" deepnote_cell_type="code" deepnote_sorting_key="88" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_transformation_2_explanations = \"\"\"\nProvide some explanations on why you believe it is important to perform this data transformation and its impacts\n\"\"\"" id="DGuIGxuFQhZj"
# <Student to fill this section and then remove this comment>
data_transformation_2_explanations = """
Many linear machine larning models use distance based metrics and are sensitive to the scale of the features.
We therefor must ensure that the features are scaled appropriately to ensure one feature isn't automatically deemed more important than 
another just because of the inherent scale of data (e.g. number of seats 0 to 5 vs mileage 0 to 200000).

The scaling method most robust against outliers is standard deviation-based scaling, which maps one standard deviation around the mean to the range [-1, 1].

Using this transformation should improve the ability of models to learn to utilize all features.
"""

# %% cell_id="80278b4995044fdf990f2cf0d7473108" deepnote_block_group="62b64ba6f2e349868080b31d3ae7a3d2" deepnote_cell_type="code" deepnote_sorting_key="89" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_transformation_2_explanations', value=data_transformation_2_explanations)" id="0fWVr_nAQhkf"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_2_explanations', value=data_transformation_2_explanations)

# %% [markdown] cell_id="093412db0b044252a99eea4839bd977f" deepnote_block_group="e4822bceb27c46d099ca376edf650d38" deepnote_cell_type="markdown" deepnote_sorting_key="90" deepnote_source="### D.3 Data Transformation <put_name_here>\n" id="nw8W-JpHdGlC"
# ### D.3 Data Transformation <put_name_here>
#

# %% cell_id="a868fbeb8e544793b052d1eb048106e9" deepnote_block_group="df6035b242724624b6943fb09b1897b4" deepnote_cell_type="code" deepnote_sorting_key="91" deepnote_source="# <Student to fill this section and then remove this comment>" id="VE_NBoquQsuv"




# %% cell_id="0eb4ff8296bf44d0ac0b7025f5db77a7" deepnote_block_group="b5a1810ce46f4094a85ec9965094e344" deepnote_cell_type="code" deepnote_sorting_key="92" deepnote_source="" id="g3zcGQlfMCP-"

# %% cell_id="1137fe12c9a941e79a12080d46507ada" deepnote_block_group="5bc440183c884bec9666f64268e9a419" deepnote_cell_type="code" deepnote_sorting_key="93" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_transformation_3_explanations = \"\"\"\nProvide some explanations on why you believe it is important to perform this data transformation and its impacts\n\"\"\"" id="RK-j77QRQsxr"
# <Student to fill this section and then remove this comment>
data_transformation_3_explanations = """
Provide some explanations on why you believe it is important to perform this data transformation and its impacts
"""

# %% cell_id="d71c5a3b03974e889e053d2f636dc573" deepnote_block_group="6dbd91ae5b5d4f89b344f9b6b454a60f" deepnote_cell_type="code" deepnote_sorting_key="94" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_transformation_3_explanations', value=data_transformation_3_explanations)" id="H0cpp9aCQs0K"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_3_explanations', value=data_transformation_3_explanations)

# %% [markdown] cell_id="fc5bec9ddd4245b2a946a11dfd9405f4" deepnote_block_group="b1b9f632fd774254bb682190e40efae8" deepnote_cell_type="markdown" deepnote_sorting_key="95" deepnote_source="### D.n Fixing \"\\<describe_issue_here\\>\"\n\n> You can add more cells related to data preparation in this section" id="fvT1FAD7MP6d"
# ### D.n Fixing "\<describe_issue_here\>"
#
# > You can add more cells related to data preparation in this section

# %% cell_id="e2327c11ad8c403e8a342732d46e5568" deepnote_block_group="fee0c7aaa76745f0959b012135569c67" deepnote_cell_type="code" deepnote_sorting_key="96" deepnote_source="# <Student to fill this section and then remove this comment>" id="YqbadwJ4MP_H"
# <Student to fill this section and then remove this comment>

# %% cell_id="a10b67f8143a4bfda2734d35d07ef039" deepnote_block_group="1adf2975fcbf4ea9912b866290f9e349" deepnote_cell_type="code" deepnote_sorting_key="97" deepnote_source="" id="RxQajLlx_Ci2"

# %% cell_id="d318444aad764b9dafb25eb90299cea6" deepnote_block_group="eb2f3e4a606f45da9bcb4a14dfb6ce69" deepnote_cell_type="code" deepnote_sorting_key="98" deepnote_source="# <Student to fill this section and then remove this comment>\ndata_transformation_n_explanations = \"\"\"\nProvide some explanations on why you believe it is important to perform this data transformation and its impacts\n\"\"\"" id="V5dYUfTV_Dja"
# <Student to fill this section and then remove this comment>
data_transformation_n_explanations = """
Provide some explanations on why you believe it is important to perform this data transformation and its impacts
"""

# %% cell_id="c54d088faa33483eb8bca6ee3af562bd" deepnote_block_group="36bf9edfab134ddaa386c35a9870f268" deepnote_cell_type="code" deepnote_sorting_key="99" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='data_transformation_n_explanations', value=data_transformation_n_explanations)" id="Wi0yK5kg_D8M"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='data_transformation_n_explanations', value=data_transformation_n_explanations)

# %% [markdown] cell_id="5cdf685ac5354aeb8331fb4f1bc3313f" deepnote_block_group="7188784f9768456eb8a03f56b03d7952" deepnote_cell_type="markdown" deepnote_sorting_key="100" deepnote_source="---\n## E. Save Datasets\n\n> Do not change this code" id="s0CJolMhdmLf"
# ---
# ## E. Save Datasets
#
# > Do not change this code

# %% cell_id="b9896c2c30144b20adbc83d7d364db7d" deepnote_block_group="129f819e9c4f4e56b5b1fb07eb1286d6" deepnote_cell_type="code" deepnote_sorting_key="101" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n\ntry:\n  X_train.to_csv(at.folder_path / 'X_train.csv', index=False)\n  y_train.to_csv(at.folder_path / 'y_train.csv', index=False)\n\n  X_val.to_csv(at.folder_path / 'X_val.csv', index=False)\n  y_val.to_csv(at.folder_path / 'y_val.csv', index=False)\n\n  X_test.to_csv(at.folder_path / 'X_test.csv', index=False)\n  y_test.to_csv(at.folder_path / 'y_test.csv', index=False)\nexcept Exception as e:\n  print(e)" id="hwIgKOsGdrf3"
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

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

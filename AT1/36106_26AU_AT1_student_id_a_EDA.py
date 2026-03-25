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

# %% [markdown] cell_id="5b92d743bdc64eddaaccd536374490c2" deepnote_block_group="a21c28ee464441968bfba4c3aeced7bf" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Experiment Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Experiment Notebook**
#
#

# %% [markdown] cell_id="233b52b9105e41ab80b97cae77b88ca4" deepnote_block_group="12035d918e5c4588a5aac759ca0b5db4" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="bce615e01630487d9ab04dcf77181a0f" deepnote_block_group="f039ca67654a444c85618c1bebdc6753" deepnote_cell_type="code" deepnote_content_hash="3596a17b" deepnote_execution_finished_at="2026-02-07T01:42:47.144Z" deepnote_execution_started_at="2026-02-07T01:42:15.275Z" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=31869 execution_start=1770428535275 id="S8jFaNXqvV5W" source_hash="3596a17b"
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


# %% [markdown] cell_id="46e77a80195d4c239c4a6b64d57c7820" deepnote_block_group="38d632397559458297590e81e6197039" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information\n" id="tQgxLRrvjiJb"
# ---
# ## Student Information
#

# %% cell_id="57ef459b8eff4b2f9c0369edac8fff1b" deepnote_block_group="8141470488c14e458fdd64d2c812c5ed" deepnote_cell_type="code" deepnote_content_hash="941286d9" deepnote_execution_finished_at="2026-02-07T01:42:47.193Z" deepnote_execution_started_at="2026-02-07T01:42:47.192Z" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=1 execution_start=1770428567192 id="myInzupuNbU2" source_hash="941286d9"
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="0698eb1a0f0d4060ac926effc2db1273" deepnote_block_group="afaa288325ce43cc912d4f9d484ba7f9" deepnote_cell_type="code" deepnote_content_hash="d61840fc" deepnote_execution_finished_at="2026-02-07T01:42:49.684Z" deepnote_execution_started_at="2026-02-07T01:42:47.240Z" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2444 execution_start=1770428567240 id="o0j_LJKrNbZI" source_hash="d61840fc"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="aaddaca7d8be48218b8ce9f4b91da419" deepnote_block_group="cb4ebae56f334591abbd2fb8dfb78e2f" deepnote_cell_type="code" deepnote_content_hash="31b17320" deepnote_execution_finished_at="2026-02-07T01:42:52.102Z" deepnote_execution_started_at="2026-02-07T01:42:49.728Z" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2374 execution_start=1770428569728 id="as3LQSCbNbcZ" source_hash="31b17320"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="601b4ad4cc2d4140b8d22bf8ce7c3a2c" deepnote_block_group="ec4c4c53a83046ce8d2a14d1ddc5f7a5" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="jM39DExClCc5"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="01b1e1b7e9ca44938dc0c8f8ad36d8cf" deepnote_block_group="99cd41b089f84795baa3c8d21ba9b348" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="dbb04f7694014fc08e1c565677bd369b" deepnote_block_group="50705822ade24bafba7f4ab654614a09" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:42:52.149Z" deepnote_execution_started_at="2026-02-07T01:42:52.148Z" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=1 execution_start=1770428572148 id="D79tb2V-lVpJ" source_hash="3ef699bd"
# %pip install -q scikit-learn pandas matplotlib altair vl-convert-python

# %% [markdown] cell_id="27e3ea8d544a4350ae217088e7d93604" deepnote_block_group="20293f86b35b48759616a0131ba40a11" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="ca1cdfebff8c43559df6fcab035234f1" deepnote_block_group="a171ecdb91c04e71bd9bfd8447f0c29f" deepnote_cell_type="code" deepnote_content_hash="b73b6a6f" deepnote_execution_finished_at="2026-02-07T01:42:52.327Z" deepnote_execution_started_at="2026-02-07T01:42:52.196Z" deepnote_sorting_key="11" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nimport pandas as pd\nimport altair as alt" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=131 execution_start=1770428572196 id="GBEAwdncnlAx" source_hash="b73b6a6f"
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt
alt.renderers.enable('png')

# %% [markdown] cell_id="c8605f77f0e143a5a78529539bcd1c07" deepnote_block_group="db8bfd2408b94a80aabb63d12702e3e7" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Project Description\n" id="z_7L9cwS7jZk"
# ---
# ## A. Project Description
#

# %% cell_id="7ae6f983195547628db14a57ec9e25d0" deepnote_block_group="6c09d1d3c20b48a2a987472cb2650685" deepnote_cell_type="code" deepnote_content_hash="ea1167f5" deepnote_execution_finished_at="2026-02-07T01:42:52.372Z" deepnote_execution_started_at="2026-02-07T01:42:52.372Z" deepnote_sorting_key="13" deepnote_source="# <Student to fill this section and then remove this comment>\n\nbusiness_objective = \"\"\"\nExplain clearly what is the goal of this project for the business. How will the results be used? What will be the impact of accurate or incorrect results?\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428572372 id="vMqfhzHiNbfR" source_hash="ea1167f5"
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

# %% cell_id="77afde46944c4561b4028fd49121e487" deepnote_block_group="f9df3c7bb5114d21955fc5b058d61a4e" deepnote_cell_type="code" deepnote_content_hash="661d76b1" deepnote_execution_finished_at="2026-02-07T01:42:55.104Z" deepnote_execution_started_at="2026-02-07T01:42:52.416Z" deepnote_sorting_key="14" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='business_objective', value=business_objective)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2688 execution_start=1770428572416 id="heZipopINgr0" source_hash="661d76b1"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_objective', value=business_objective)

# %% [markdown] cell_id="8401a87b67794a2a87a10f9973a29002" deepnote_block_group="bec13ce271034a8babc65216d917d869" deepnote_cell_type="markdown" deepnote_sorting_key="15" deepnote_source="---\n## B. Dataset Understanding (Global Interpretation)" id="P0zsEPshwy1K"
# ---
# ## B. Dataset Understanding (Global Interpretation)

# %% cell_id="231e1f9acd94476ebbfb6130b169acf4" deepnote_block_group="a50f021e26fb48b8ad1cccadf168a1a6" deepnote_cell_type="code" deepnote_content_hash="64f4f13" deepnote_execution_finished_at="2026-02-07T01:43:02.105Z" deepnote_execution_started_at="2026-02-07T01:42:55.152Z" deepnote_sorting_key="16" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load training data\ntry:\n  training_df = pd.read_csv(at.folder_path / \"vehicles_price_training.csv\")\n  validation_df = pd.read_csv(at.folder_path / \"vehicles_price_validation.csv\")\n  testing_df = pd.read_csv(at.folder_path / \"vehicles_price_testing.csv\")\nexcept Exception as e:\n  print(e)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=6953 execution_start=1770428575152 id="NKgOzSn-w0eq" source_hash="64f4f13"
# DO NOT MODIFY THE CODE IN THIS CELL
# Load training data
try:
  training_df = pd.read_csv(at.folder_path / "vehicles_price_training.csv")
  validation_df = pd.read_csv(at.folder_path / "vehicles_price_validation.csv")
  testing_df = pd.read_csv(at.folder_path / "vehicles_price_testing.csv")
except Exception as e:
  print(e)

# %% [markdown] cell_id="71172e1f1a724bc294fbb7f61fa047c7" deepnote_block_group="891beee2cf7b406d91a8ab294b211a48" deepnote_cell_type="markdown" deepnote_sorting_key="17" deepnote_source="### B.1 Explore Training Set\n\n\n> You can add more cells in this section" id="gL5f0ePt0SGX"
# ### B.1 Explore Training Set

# %% cell_id="f6958808b9b140e69f333cbed5780c54" deepnote_block_group="8ea49368e0054efba79a89261873a49a" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:02.156Z" deepnote_execution_started_at="2026-02-07T01:43:02.156Z" deepnote_sorting_key="18" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428582156 id="OfWPmPTD0UGo" source_hash="3ef699bd"
# Print size of the datasets:
print(f"Dataset sizes: training={training_df.shape}, validation={validation_df.shape}, testing={testing_df.shape}")


# %% cell_id="b60bc357e2f0444e9937807f8dfe6553" deepnote_block_group="d126b38a8e6b4a729474f1faaf0b4b41" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:02.204Z" deepnote_execution_started_at="2026-02-07T01:43:02.204Z" deepnote_sorting_key="19" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428582204 id="SwAYpVzjKsvh" source_hash="b623e53d"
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


# %% cell_id="281d82f1f6a54c9dbfde0f5b60d3f9fa" deepnote_block_group="fb58b728ce7d4f97868b955e1fe37bf3" deepnote_cell_type="code" deepnote_content_hash="6b92d6aa" deepnote_execution_finished_at="2026-02-07T01:43:02.252Z" deepnote_execution_started_at="2026-02-07T01:43:02.252Z" deepnote_sorting_key="20" deepnote_source="# <Student to fill this section and then remove this comment>\ntraining_set_insights = \"\"\"\nprovide a detailed analysis on the training set, its dimensions, information, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428582252 id="Q_UzEe3uN0g8" source_hash="6b92d6aa"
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


# %% cell_id="dfe3948f49ef4ee58537461fa70f7a62" deepnote_block_group="5e597fa77a9d4879bec393b60e01c45c" deepnote_cell_type="code" deepnote_content_hash="b94b8e54" deepnote_execution_finished_at="2026-02-07T01:43:04.607Z" deepnote_execution_started_at="2026-02-07T01:43:02.300Z" deepnote_sorting_key="21" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='training_set_insights', value=training_set_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2307 execution_start=1770428582300 id="e2pRrLS-N03g" source_hash="b94b8e54"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='training_set_insights', value=training_set_insights)

# %% [markdown] cell_id="ff04300220d349fc94c70b4297c0edf0" deepnote_block_group="bffc4ac60be647f4be331cef3342d6c0" deepnote_cell_type="markdown" deepnote_sorting_key="22" deepnote_source="### B.2 Explore Validation Set\n\n> You can add more cells in this section" id="o16zbGxD1RH3"
# ### B.2 Explore Validation Set
#

# %% cell_id="559b7884a6184b0b8f875538bce7a02f" deepnote_block_group="74361a2e4fc24a75bdf5830d941d03b3" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:04.648Z" deepnote_execution_started_at="2026-02-07T01:43:04.648Z" deepnote_sorting_key="23" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428584648 id="Iqewj7ws0UJ3" source_hash="3ef699bd"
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

import pandas as pd
import numpy as np
import altair as alt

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

# %% cell_id="53f95e0e6a5d4ead9a4dc6b5c1ae6054" deepnote_block_group="13c449867c804f6eb2b6527e561f935f" deepnote_cell_type="code" deepnote_content_hash="5021e71" deepnote_execution_finished_at="2026-02-07T01:43:04.736Z" deepnote_execution_started_at="2026-02-07T01:43:04.736Z" deepnote_sorting_key="25" deepnote_source="# <Student to fill this section and then remove this comment>\nvalidation_set_insights = \"\"\"\nprovide a detailed analysis on the validation set, its dimensions, information, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428584736 id="iJTfde9HN9EQ" source_hash="5021e71"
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

# %% cell_id="4b156469ed76417fa15809a19dd5b464" deepnote_block_group="65000186941d41c0aa5b7259f77cee6d" deepnote_cell_type="code" deepnote_content_hash="b18b0a53" deepnote_execution_finished_at="2026-02-07T01:43:07.554Z" deepnote_execution_started_at="2026-02-07T01:43:05.144Z" deepnote_sorting_key="26" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='validation_set_insights', value=validation_set_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2410 execution_start=1770428585144 id="1tFt6Zk-N9Gv" source_hash="b18b0a53"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='validation_set_insights', value=validation_set_insights)

# %% [markdown] cell_id="c8d372e31c924960afe7231df8faa58b" deepnote_block_group="abf557bddf494ff6963dce323a032c85" deepnote_cell_type="markdown" deepnote_sorting_key="27" deepnote_source="### B.3 Explore Testing Set\n\n> You can add more cells in this section" id="xoGG45mM1pXT"
# ### B.3 Explore Testing Set
#
# We will redo most the analysis again.

# %% cell_id="0794304be91c4792a7eecaae39c699b2" deepnote_block_group="e1f2da64aeba4688a89282c457cdd8b5" deepnote_cell_type="code" deepnote_content_hash="2f66fb4c" deepnote_execution_finished_at="2026-02-07T01:43:07.597Z" deepnote_execution_started_at="2026-02-07T01:43:07.597Z" deepnote_sorting_key="28" deepnote_source="# <Student to fill this section>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428587597 id="u2lHgY4g0UMv" source_hash="2f66fb4c"

df = testing_df.copy()
from IPython.display import display

print(df.info())

display(df.describe(include='all').T)

check_columns_match(training_df, df)

check_numerical_columns(df, numerical_cols)
check_categorical_columns(df, categorical_cols)
check_categorical_columns(df, ordinal_cols)


# %% cell_id="3c4eff682f794c219bfaee553ff37aa9" deepnote_block_group="940d08b540124e9e9bccf523deae011d" deepnote_cell_type="code" deepnote_content_hash="ced11e8c" deepnote_execution_finished_at="2026-02-07T01:43:07.688Z" deepnote_execution_started_at="2026-02-07T01:43:07.688Z" deepnote_sorting_key="30" deepnote_source="# <Student to fill this section and then remove this comment>\ntesting_set_insights = \"\"\"\nprovide a detailed analysis on the testing set, its dimensions, information, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428587688 id="QYkgb12_OHQX" source_hash="ced11e8c"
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

# %% cell_id="a7dd817f90dc47b5bb5cf48ecb28b4bd" deepnote_block_group="937e561caad249a0a4209340cc433681" deepnote_cell_type="code" deepnote_content_hash="72668ca4" deepnote_execution_finished_at="2026-02-07T01:43:10.103Z" deepnote_execution_started_at="2026-02-07T01:43:07.732Z" deepnote_sorting_key="31" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='testing_set_insights', value=testing_set_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2371 execution_start=1770428587732 id="YRdJ4lNPOHVj" source_hash="72668ca4"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='testing_set_insights', value=testing_set_insights)

# %% [markdown] cell_id="e5ed2f78170b4ffaa6658d73d7f1fef8" deepnote_block_group="6a7ac3d53cc5418ea46aa3ec49528209" deepnote_cell_type="markdown" deepnote_sorting_key="32" deepnote_source="---\n## C. Feature Understanding (Local Interpretation)" id="yq332GWq0AKR"
# ---
# ## C. Feature Understanding (Local Interpretation)

# %% [markdown] cell_id="5893e34355b34431896f0954f115c582" deepnote_block_group="caa857edd6ae4cca9b9b25910780a301" deepnote_cell_type="markdown" deepnote_sorting_key="33" deepnote_source="### C.1 Explore Target Variable\n\n> Save the name of column used as the target variable and call it `target_name`\n\n> You can add more cells in this section" id="bpaUZpXh2Myp"
# ### C.1 Explore Target Variable
#

# %% cell_id="46457e0a5104472a956c8d9d7c66cba6" deepnote_block_group="6691ea4b777046baa1456409b9f5811e" deepnote_cell_type="code" deepnote_content_hash="4893f28b" deepnote_execution_finished_at="2026-02-07T01:43:10.148Z" deepnote_execution_started_at="2026-02-07T01:43:10.148Z" deepnote_sorting_key="34" deepnote_source="# <Student to fill this section and then remove this comment>\n\ntarget_name = ''" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428590148 id="-D7GFBIV2Sbx" source_hash="4893f28b"
# Save the name of column used as the target variable and call it `target_name`
target_name = 'price'

# %%
# Print summary statistics on the target variable in the training set:
# pd.options.display.float_format = None # '{:.2f}'.format
training_df_cleaned[[target_name]].describe().round(0)

# %% cell_id="5c41d0dc0e494c90a2efa8d49a70b4df" deepnote_block_group="48f27c0daa5d4e03b571b6b8a3c500d3" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:10.192Z" deepnote_execution_started_at="2026-02-07T01:43:10.192Z" deepnote_sorting_key="35" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428590192 id="dBWxKX6gKq4U" source_hash="b623e53d"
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


# %% cell_id="3cbc1699e85c4c42be6ff259c40ab880" deepnote_block_group="4118b66c2fc240e7b35a175531f7b28f" deepnote_cell_type="code" deepnote_content_hash="36c82d40" deepnote_execution_finished_at="2026-02-07T01:43:10.240Z" deepnote_execution_started_at="2026-02-07T01:43:10.240Z" deepnote_sorting_key="36" deepnote_source="# <Student to fill this section and then remove this comment>\ntarget_insights = \"\"\"\nprovide a detailed analysis on the target variable, its distribution, limitations, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428590240 id="xxwzFXQaOaA3" source_hash="36c82d40"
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

# %% cell_id="c15b0eba989840768ba877fe417efea8" deepnote_block_group="e2b9ca8b07634517be2f9116ec739150" deepnote_cell_type="code" deepnote_content_hash="93f0aed9" deepnote_execution_finished_at="2026-02-07T01:43:13.144Z" deepnote_execution_started_at="2026-02-07T01:43:10.284Z" deepnote_sorting_key="37" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='target_insights', value=target_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2860 execution_start=1770428590284 id="pZNDAuBNOaDv" source_hash="93f0aed9"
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

# %% [markdown] cell_id="7878aff6440c4e9da910554652e58808" deepnote_block_group="2d5da25a6898426caa4cc1252ee69b2a" deepnote_cell_type="markdown" deepnote_sorting_key="38" deepnote_source="### C.2 Explore Feature of Interest `\\<put feature name here\\>`\n\n> You can add more cells in this section" id="Ig93bpyM2RGY"
# ### C.2 Explore Feature of Interest `manufacturing_year`

# %% cell_id="393a31a0248546488d1f79808fdc4208" deepnote_block_group="b43410d74a5042d89b6932a8bacd11ab" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:13.188Z" deepnote_execution_started_at="2026-02-07T01:43:13.188Z" deepnote_sorting_key="39" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428593188 id="GLxrz5Zb2TVo" source_hash="3ef699bd"
# <Student to fill this section and then remove this comment>
analyze_col('manufacturing_year')

# %% cell_id="795fb12787984b9cb0d7006606c65669" deepnote_block_group="90dfbeaeeb474f9d9b206fa36b7ae108" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:13.232Z" deepnote_execution_started_at="2026-02-07T01:43:13.232Z" deepnote_sorting_key="40" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428593232 id="rqMxF6gPKqGB" source_hash="b623e53d"

# %% cell_id="2fd7cc19523140c4aa0a7256292900c8" deepnote_block_group="4ba524ac595b468eab8991d98a71c020" deepnote_cell_type="code" deepnote_content_hash="b8fafde4" deepnote_execution_finished_at="2026-02-07T01:43:13.280Z" deepnote_execution_started_at="2026-02-07T01:43:13.280Z" deepnote_sorting_key="41" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_1_insights = \"\"\"\nprovide a detailed analysis on the selected feature, its distribution, limitations, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428593280 id="OE1DfiSoOkGF" source_hash="b8fafde4"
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

# %% cell_id="dd0a630bd4774085bc2ec7fc44d8a252" deepnote_block_group="02a2f48a6e0e424f8f0db7a30dbacdda" deepnote_cell_type="code" deepnote_content_hash="25669f13" deepnote_execution_finished_at="2026-02-07T01:43:15.632Z" deepnote_execution_started_at="2026-02-07T01:43:13.324Z" deepnote_sorting_key="42" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_1_insights', value=feature_1_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2308 execution_start=1770428593324 id="FFBRUwxKOkJE" source_hash="25669f13"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_1_insights', value=feature_1_insights)

# %% [markdown] cell_id="e7ab5991f0e7465fabca997271755ae9" deepnote_block_group="3bc7510503154a57849ab68ab47c0d4b" deepnote_cell_type="markdown" deepnote_sorting_key="43" deepnote_source="### C.3 Explore Feature of Interest `\\<put feature name here\\>`\n\n> You can add more cells in this section" id="pKmMB-ZiOmcT"
# ### C.3 Explore Feature of Interest `kilometres_driven`
#

# %% cell_id="c48328cd6acc4052874d61dc9278efae" deepnote_block_group="db024486a55f46b7a7337aa8a6c1fe3e" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:15.680Z" deepnote_execution_started_at="2026-02-07T01:43:15.680Z" deepnote_sorting_key="44" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428595680 id="0V5AB3M8Omrj" source_hash="3ef699bd"
# <Student to fill this section and then remove this comment>
analyze_col('kilometres_driven')

# %% cell_id="8563e4fe0b504c52b67bece9cb63b6ed" deepnote_block_group="c0197d13042749cdb52e604327c4e504" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:15.724Z" deepnote_execution_started_at="2026-02-07T01:43:15.724Z" deepnote_sorting_key="45" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428595724 id="XpaSPpoHKpdw" source_hash="b623e53d"

# %% cell_id="3218d446c5b042bea2f397d73cba3f13" deepnote_block_group="fd02d828974d49d2a90aa096b78f599d" deepnote_cell_type="code" deepnote_content_hash="d57da475" deepnote_execution_finished_at="2026-02-07T01:43:16.144Z" deepnote_execution_started_at="2026-02-07T01:43:16.144Z" deepnote_sorting_key="46" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeature_2_insights = \"\"\"\nprovide a detailed analysis on the selected feature, its distribution, limitations, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428596144 id="e0i1JDjZOm0D" source_hash="d57da475"
# <Student to fill this section and then remove this comment>

feature_2_insights = """

The 'kilometres_driven' feature represents the total distance the car has been driven at the time of sale.
It is a numerical feature continuous variable and seems to follow long tail L-shaped decay distribution when plotted against the target variable price.

Mean kilometers driven are 145k, 60k and 5k for the training, validation and testing dataset respectively.

The loess curve of the training dataset shows an average decay of 3000 AUD in price per additional 50k driven up to 150,000km and an additional 1000 AUD decay per 50k kilometers driven after 150,000km (up to 500,000km).

The validation dataset has a marked local minima in price shortly after the 50,000km mark, likely representing corporate (or rental!) cars offloaded after their first lease term.
"""

# %% cell_id="750aac9659bf426688d60871667397a5" deepnote_block_group="fb3c179291124261a6feabc57c5114c4" deepnote_cell_type="code" deepnote_content_hash="d14948ac" deepnote_execution_finished_at="2026-02-07T01:43:18.531Z" deepnote_execution_started_at="2026-02-07T01:43:16.192Z" deepnote_sorting_key="47" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_2_insights', value=feature_2_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2339 execution_start=1770428596192 id="Z7iTAGpyOm8e" source_hash="d14948ac"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_2_insights', value=feature_2_insights)

# %% [markdown] cell_id="eb246bdac4424ece823e97e986261387" deepnote_block_group="302c3cbe6f0247e5860c1d3ec36c6c5a" deepnote_cell_type="markdown" deepnote_sorting_key="48" deepnote_source="### C.4 Explore Feature of Interest `\\<put feature name here\\>`\n\n> You can add more cells in this section" id="Cx7ZgRrROnyy"
# ### C.4 Explore Feature of Interest `fuel_consumption`
#
# > You can add more cells in this section

# %% cell_id="abb6552373f64d3f8ba6f98bbd0296a7" deepnote_block_group="27e4e5340bd34df7b712021300ff5638" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:18.572Z" deepnote_execution_started_at="2026-02-07T01:43:18.572Z" deepnote_sorting_key="49" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428598572 id="vr28rI80On7T" source_hash="3ef699bd"
# <Student to fill this section and then remove this comment>
analyze_col('fuel_consumption')

# %% cell_id="2fa5c4fb845c44d481d736dbd723039b" deepnote_block_group="4c5149febcee4792b47e8a9deb1bb7a3" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:18.620Z" deepnote_execution_started_at="2026-02-07T01:43:18.620Z" deepnote_sorting_key="50" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428598620 id="zk1PoYyaKo5r" source_hash="b623e53d"

# %% cell_id="119e488685b041c480a9e7a36b37d12d" deepnote_block_group="ec0de93974d9479d9f4584235d8b75de" deepnote_cell_type="code" deepnote_content_hash="abc3526c" deepnote_execution_finished_at="2026-02-07T01:43:18.664Z" deepnote_execution_started_at="2026-02-07T01:43:18.664Z" deepnote_sorting_key="51" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeature_3_insights = \"\"\"\nprovide a detailed analysis on the selected feature, its distribution, limitations, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428598664 id="WJcwst7HOn-I" source_hash="abc3526c"
# <Student to fill this section and then remove this comment>

feature_3_insights = """
The 'fuel_consumption' feature represents the fuel consumption of the car in liters per 100 kilometers (L/100km).
It is a numerical feature and seems to follow a slightly u-shaped distribution centere at around 7L/100km when plotted against the target variable price,
likely because cars with improved fuel efficiency are likely newer and thus still more expensive, and cars with higher fuel consumption are likely 
heavier luxury, sports or utility vehicles.
"""

# %% cell_id="ad93f45ad0544c3fb97ce2319ed613be" deepnote_block_group="7b2fcadbf38e4386975116dd472ed42f" deepnote_cell_type="code" deepnote_content_hash="b9d49920" deepnote_execution_finished_at="2026-02-07T01:43:21.104Z" deepnote_execution_started_at="2026-02-07T01:43:18.708Z" deepnote_sorting_key="52" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_3_insights', value=feature_3_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2396 execution_start=1770428598708 id="7HzztMCjOoJT" source_hash="b9d49920"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_3_insights', value=feature_3_insights)

# %% [markdown] cell_id="571034a21c4e43dea8c78456cd2ef9e9" deepnote_block_group="5970042381084a388a9b2a8ad3641ed4" deepnote_cell_type="markdown" deepnote_sorting_key="53" deepnote_source="### C.n Explore Feature of Interest `\\<put feature name here\\>`\n\n> You can add more cells related to other feeatures in this section" id="5TdwRR4nKxYc"
# ### C.n Explore Feature of Interest `vehicle_brand`
#

# %% cell_id="75969860c35343eba9a23d7d5bf06718" deepnote_block_group="bec2f20e671749919aa523127ddc5f2a" deepnote_cell_type="code" deepnote_content_hash="3ef699bd" deepnote_execution_finished_at="2026-02-07T01:43:21.148Z" deepnote_execution_started_at="2026-02-07T01:43:21.148Z" deepnote_sorting_key="54" deepnote_source="# <Student to fill this section and then remove this comment>" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428601148 id="3crING56KxmO" source_hash="3ef699bd"
analyze_col('vehicle_brand')

# %% cell_id="c02b196dff8146119989688fb3c80e22" deepnote_block_group="55be9caa92814f3ab7eee1a5dec12a2d" deepnote_cell_type="code" deepnote_content_hash="b623e53d" deepnote_execution_finished_at="2026-02-07T01:43:21.192Z" deepnote_execution_started_at="2026-02-07T01:43:21.192Z" deepnote_sorting_key="55" deepnote_source="" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428601192 id="inXnZKRx6SvS" source_hash="b623e53d"

# %% cell_id="2c20914312d746f0bee6894cd87e8b5f" deepnote_block_group="656549779798481980dcf0966fac694f" deepnote_cell_type="code" deepnote_content_hash="e4269985" deepnote_execution_finished_at="2026-02-07T01:43:21.240Z" deepnote_execution_started_at="2026-02-07T01:43:21.240Z" deepnote_sorting_key="56" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeature_n_insights = \"\"\"\nprovide a detailed analysis on the selected feature, its distribution, limitations, issues, ...\n\"\"\"" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=0 execution_start=1770428601240 id="0OqzX7ar6TGR" source_hash="e4269985"
# <Student to fill this section and then remove this comment>

feature_n_insights = """
The 'vehicle_brand' feature represents the brand of the car, such as Toyota, Ford, BMW, etc. It is a categorical feature.

In total 76 different brands are represented in all dataset, but many brands only with a small number of vehicles.

There seems to be a correlation of of luxury brands such as Mercedes, BMW, Audi, Landrover with higher prices.
"""

# %% cell_id="b23a7ce235464058ac9cdcbf2d11e429" deepnote_block_group="32a4e370606748d1b09873cef09e9e58" deepnote_cell_type="code" deepnote_content_hash="934e742" deepnote_execution_finished_at="2026-02-07T01:43:23.627Z" deepnote_execution_started_at="2026-02-07T01:43:21.284Z" deepnote_sorting_key="57" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_n_insights', value=feature_n_insights)" execution_context_id="c553c421-c89c-4867-8b9b-a14e684dfbb2" execution_millis=2343 execution_start=1770428601284 id="aC4HtZQ16TPw" source_hash="934e742"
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

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

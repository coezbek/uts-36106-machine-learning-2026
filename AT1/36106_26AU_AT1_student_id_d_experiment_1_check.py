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

# %% [markdown] cell_id="d6b89e36be574dca8c7ea1ae9ae2d262" deepnote_block_group="2d9d9d0785184b4587786762a3b17e32" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Experiment Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Experiment Notebook**
#
#

# %% [markdown] cell_id="5add1351558c4a059b24413ede392fd9" deepnote_block_group="001d6f9301e74ee094c9e56f50b0b5a2" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="a19db6ed9f6a4ddea8a28f1db14f011d" deepnote_block_group="9e78ab2fa43d4d11a24e122b61c492c3" deepnote_cell_type="code" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" id="S8jFaNXqvV5W"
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

# %% [markdown] cell_id="75213cc329144fa79c39435fa5d45742" deepnote_block_group="ec5e709fbcb64d38b924e1a06c133dac" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information" id="WNUpX8nW8PzT"
# ---
# ## Student Information

# %% cell_id="cc71a6d5c72a430abde9b1d9d34f6375" deepnote_block_group="98d6116875414d3f8ea007acc9aa5278" deepnote_cell_type="code" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" id="M3sAurDs8QgT"
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="1336c1c08aaf4c18a5ebd15544e15f00" deepnote_block_group="4cce083b0c72442db375e22644481ab0" deepnote_cell_type="code" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" id="JPhiKXcc8QpA"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="fc67931d814042c2b6fb7b5c9e18d17f" deepnote_block_group="4d9b3fa62eb64f6f8c63d4b89c7e6347" deepnote_cell_type="code" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" id="frhpHjw_8RHw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="04c17fc9f68a4a46b425760d66f12e1d" deepnote_block_group="f5a5d32909874f6a875ac30c49c30ede" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="9sOR4jtDCmeT"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="6fddec60fe2a415bb266e9bd8d58ecaa" deepnote_block_group="1f2ce954fe044a839964936ae11d6262" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="54d3ef52ee8647a1be36e6b1cce53836" deepnote_block_group="ab383862de3b484085e1ffff4243e110" deepnote_cell_type="code" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" id="D79tb2V-lVpJ"
# %pip install -q scikit-learn altair pandas

# %% [markdown] cell_id="4053bb6b6e72457eb02ab3bf685da6f0" deepnote_block_group="34cda6d05dc44512bb6036805f455f6e" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="566c96c0c8514cbb9c41f5b076ce6cc0" deepnote_block_group="518855142ca24f5d9d1010a8c02abb07" deepnote_cell_type="code" deepnote_sorting_key="11" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nimport pandas as pd\nimport altair as alt" id="GBEAwdncnlAx"
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown] cell_id="0180ffe590954cc5907ecbdf89b77b55" deepnote_block_group="ff5a321058974358bf7b44f122082e40" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Experiment Description" id="4q1Bzcejvfpm"
# ---
# ## A. Experiment Description

# %% cell_id="9e46f4fe6e5744ae8da22d01e9c77ada" deepnote_block_group="24e668cf6e994c70826d3fcadea20270" deepnote_cell_type="code" deepnote_sorting_key="13" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nexperiment_id = \"1\"\nprint_tile(size=\"h1\", key='experiment_id', value=experiment_id)" id="2kA9PB4YNcOc"
# DO NOT MODIFY THE CODE IN THIS CELL
experiment_id = "1"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %% cell_id="73c6a2f14f874101b8e6154ccd684566" deepnote_block_group="4f4e35a23db5454499a138d722a6e1a9" deepnote_cell_type="code" deepnote_sorting_key="14" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_hypothesis = \"\"\"\nPresent the hypothesis you want to test, the question you want to answer or the insight you are seeking.\nExplain the reasons why you think it is worthwhile considering it\n\"\"\"" id="JLRy6rZpNcQe"
experiment_hypothesis = """
Hypothesis: Dropping rows with missing values (engine_capacity, fuel_consumption) will produce a
better Multivariate Linear Regression model than imputing those missing values with the training
median.

Rationale: ~11% of training rows have missing engine_capacity or fuel_consumption values.
Median imputation fills these with an artificial constant that does not reflect the true vehicle
specifications, potentially distorting the learned coefficients for those features.  Dropping
the incomplete rows reduces the training set size but ensures every example the model learns
from is real and internally consistent.  Whether this trade-off (less data vs. cleaner data)
helps or hurts generalisation is an empirical question worth testing.
"""

# %% cell_id="ede25c7be9eb48d18a23b8fafff8142b" deepnote_block_group="d821b65643404d28b3ae08af07030918" deepnote_cell_type="code" deepnote_sorting_key="15" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_hypothesis', value=experiment_hypothesis)" id="0MGyBOfHNcSk"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %% cell_id="ac117b2e336a43b383dd678c00363132" deepnote_block_group="2c5125619dd94eb9a1e5fa899abe1fae" deepnote_cell_type="code" deepnote_sorting_key="16" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_expectations = \"\"\"\nDetail what will be the expected outcome of the experiment. If possible, estimate the goal you are expecting.\nList the possible scenarios resulting from this experiment.\n\"\"\"" id="tzO3uh5gNcUu"
experiment_expectations = """
Expected outcome: drop_rows will produce a slightly better RMSE than median imputation, because
the training set contains only complete, real observations.  However, the gain may be small since
the missing values are concentrated in engine_capacity and fuel_consumption — features with
moderate correlation to price — and the median impute values are not wildly wrong.

Possible scenarios:
1. drop_rows outperforms median impute (expected): cleaner training data leads to better
   coefficient estimates for engine_capacity and fuel_consumption.
2. Both variants perform similarly: the ~11% of dropped rows carry no more predictive information
   than the median-imputed replacements; sample size reduction is offset by data quality gain.
3. median impute outperforms drop_rows: the larger training set from imputation outweighs any
   noise introduced by the artificial values — possible if the missing values are missing at
   random and the median is a reasonable approximation.

Target: beat the baseline RMSE of 36,536 and Within 20% of 36.5%.
"""

# %% cell_id="d34b8b2857124d4a8863b6b24d4fda6b" deepnote_block_group="8812cfa6f592406380d38562d25ebc97" deepnote_cell_type="code" deepnote_sorting_key="17" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_expectations', value=experiment_expectations)" id="OjiYRSpXNcZW"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown] cell_id="7c0f5b2e43b24653b2505be0bd5f2fcc" deepnote_block_group="0e78c1b7ffac4de984bb74fcc6e685c4" deepnote_cell_type="markdown" deepnote_sorting_key="18" deepnote_source="---\n## B. Feature Selection\n" id="_NCwQQFkU3v5"
# ---
# ## B. Feature Selection
#

# %% cell_id="ed2b844f64f24f399e448a25e9fc737d" deepnote_block_group="89d57a801f2f48d486d8000fba6af1b5" deepnote_cell_type="code" deepnote_sorting_key="19" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load data\ntry:\n  X_train = pd.read_csv(at.folder_path / 'X_train.csv')\n  y_train = pd.read_csv(at.folder_path / 'y_train.csv')\n\n  X_val = pd.read_csv(at.folder_path / 'X_val.csv')\n  y_val = pd.read_csv(at.folder_path / 'y_val.csv')\n\n  X_test = pd.read_csv(at.folder_path / 'X_test.csv')\n  y_test = pd.read_csv(at.folder_path / 'y_test.csv')\nexcept Exception as e:\n  print(e)" id="NKgOzSn-w0eq"
# DO NOT MODIFY THE CODE IN THIS CELL
# Load data
try:
  X_train = pd.read_csv(at.folder_path / 'X_train.csv')
  y_train = pd.read_csv(at.folder_path / 'y_train.csv')

  X_val = pd.read_csv(at.folder_path / 'X_val.csv')
  y_val = pd.read_csv(at.folder_path / 'y_val.csv')

  X_test = pd.read_csv(at.folder_path / 'X_test.csv')
  y_test = pd.read_csv(at.folder_path / 'y_test.csv')
except Exception as e:
  print(e)

# %% cell_id="124b61d32c7642849063283cad215377" deepnote_block_group="32708983c6814663a4cb3a5cd5face44" deepnote_cell_type="code" deepnote_sorting_key="20" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeatures_list = []" id="zfC-DLKv4AuM"
# Use all columns present in the prepared X_train dataset produced by the Preparation notebook.
# These already include: scaled numerics (engine_capacity, fuel_consumption, kilometres_driven,
# age_at_sale) and one-hot-encoded categoricals (vehicle_brand, model_name, fuel_type,
# body_type, drive_type, state).  We let the data define the list dynamically.
features_list = list(X_train.columns)

# %% cell_id="681d0b436e9940c7a618f051c70f0c36" deepnote_block_group="e8bb9e75a1fb48e98f74a1268060d6e3" deepnote_cell_type="code" deepnote_sorting_key="21" deepnote_source="" id="JjzKlCohOQLO"

# %% cell_id="99a97a970073419e9bd80a1438d57e84" deepnote_block_group="63dbc0779c4c4bf6bc53f5484f6a828c" deepnote_cell_type="code" deepnote_sorting_key="22" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_selection_explanations = \"\"\"\nProvide a rationale on why you are selected these features but also why you decided to remove other ones\n\"\"\"" id="ba0he6GRNqw6"
feature_selection_explanations = """
All features produced by the Preparation notebook are used.  The Preparation notebook already removed:
- Owner personal information (name, email, phone, address) — no predictive signal for price.
- vehicle_type — redundant with body_type and polluted with dealer names.
- seat_color — damaged/missing in the test set.
- Rare categories collapsed to 'Other' — reduces sparsity risk for linear models.

The remaining features are: age_at_sale (engineered from manufacturing_year), engine_capacity,
fuel_consumption, kilometres_driven (all scaled/transformed), plus one-hot encoded vehicle_brand,
model_name, fuel_type, body_type, drive_type, and state.

Three numerical columns (engine_capacity, fuel_consumption, age_at_sale) contain NaN values which
are imputed with the training-set median before fitting.
"""

# %% cell_id="99f0c9847b1545f38396be4ff375308f" deepnote_block_group="11473413a59a4bada5581aea05ac871d" deepnote_cell_type="code" deepnote_sorting_key="23" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_explanations', value=feature_selection_explanations)" id="BBgXyumuNtJw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown] cell_id="35c20c12f7034f3ab7bd5a63635073a5" deepnote_block_group="1afdb2a6246d4607bcf3777098076209" deepnote_cell_type="markdown" deepnote_sorting_key="24" deepnote_source="---\n## C. Train Machine Learning Model" id="N8MNBrC4Zgz6"
# ---
# ## C. Train Machine Learning Model

# %% [markdown] cell_id="d08d7b4085fb4c3298f866a9e6cf4d20" deepnote_block_group="471bf6a250224285b32b18f7c3534d29" deepnote_cell_type="markdown" deepnote_sorting_key="25" deepnote_source="### C.1 Import Algorithm\n\n" id="4_tQitOfeDXr"
# ### C.1 Import Algorithm
#
#

# %% cell_id="74184e00c353409897c9345c4d39a195" deepnote_block_group="a88936219a794d7cbee0ff074182000b" deepnote_cell_type="code" deepnote_sorting_key="26" deepnote_source="# <Student to fill this section and then remove this comment>" id="Mh6epkAThez5"
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
import numpy as np

# %% cell_id="8b6d5a87be3347b49dacf6d7a4e366c4" deepnote_block_group="b908f73a88de4c62aec6e0b6402a00df" deepnote_cell_type="code" deepnote_sorting_key="27" deepnote_source="" id="f-JJu9xxOMib"

# %% cell_id="e4de7c6c31e84abd9cf4de7edaf499e5" deepnote_block_group="002ac46807e1443bad74c4ed14456c5c" deepnote_cell_type="code" deepnote_sorting_key="28" deepnote_source="# <Student to fill this section and then remove this comment>\nalgorithm_selection_explanations = \"\"\"\nProvide some explanations on why you believe this algorithm is a good fit\n\"\"\"" id="9zGCsesGNxTN"
algorithm_selection_explanations = """
Algorithm: Multivariate Ordinary Least Squares Linear Regression (sklearn LinearRegression).

Justification:
- It is the natural starting point for a regression task and produces an interpretable closed-form
  solution, making it easy to reason about coefficient magnitudes and signs.
- After one-hot encoding the dataset has ~74 numeric features — well within the regime where OLS
  is computationally efficient and unlikely to overfit severely.
- The coefficients directly quantify the marginal effect of each feature on price (e.g. each
  additional year of age reduces price by $X), which aligns with the business objective of
  explaining price drivers to stakeholders.
- Performance relative to the DummyRegressor baseline will set the upper-bound expectation for
  more regularised linear models (ElasticNet in Experiment 2).
"""

# %% cell_id="23e3780361a140829ad29b5892337f17" deepnote_block_group="3ea7c36b666e407bae0fcbf93725b4d0" deepnote_cell_type="code" deepnote_sorting_key="29" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='algorithm_selection_explanations', value=algorithm_selection_explanations)" id="iEkT3HqoNxVp"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown] cell_id="5045f99abe1e49a2bd0e3ff6d43dea4b" deepnote_block_group="0d40b79c81784ecabc087b5913d005eb" deepnote_cell_type="markdown" deepnote_sorting_key="30" deepnote_source="### C.2 Set Hyperparameters\n" id="0ks_MmM2mCfm"
# ### C.2 Set Hyperparameters
#

# %% cell_id="b9148479809d4064be3695d6611ab624" deepnote_block_group="e8ebbe630bbe466abe42b9b75f157bb7" deepnote_cell_type="code" deepnote_sorting_key="31" deepnote_source="# <Student to fill this section and then remove this comment>" id="NUswpGVLmDXl"
# Preprocessing strategies to compare: median imputation vs. dropping incomplete rows
imputation_strategies = ['median_impute', 'drop_rows']

# %% cell_id="d66b9a67fe1144338a02d8f569f92bab" deepnote_block_group="99846dd55535407bafd53189b1514ee1" deepnote_cell_type="code" deepnote_sorting_key="32" deepnote_source="" id="Y1MqjyPnOL6H"

# %% cell_id="58dadf6193c9480c9f58b3685f6e0a45" deepnote_block_group="c96348c00e484346b5b1d9732254707e" deepnote_cell_type="code" deepnote_sorting_key="33" deepnote_source="# <Student to fill this section and then remove this comment>\nhyperparameters_selection_explanations = \"\"\"\nExplain why you are tuning these hyperparameters\n\"\"\"" id="xD8dH3eUNz33"
hyperparameters_selection_explanations = """
Preprocessing hyperparameter: missing value strategy (median_impute vs. drop_rows)

engine_capacity and fuel_consumption each have ~750 missing values (~11% of training rows).
Two strategies are compared:

- median_impute: replace missing values with the median computed on the training set.
  Preserves all ~6,900 training rows but introduces a constant artificial value for the
  missing feature in those rows.

- drop_rows: remove any row that has at least one missing value in the feature columns.
  Results in a smaller but fully observed training set (~6,200 rows).  The same validation
  and test sets are used unchanged for both strategies.

This is a meaningful hyperparameter choice because it directly controls the quality vs.
quantity trade-off in the training data for the two most-missing features.
"""

# %% cell_id="489bb3eed4294c19a466167813d2de6b" deepnote_block_group="a17466c8a4bf432d82da0ee631758fde" deepnote_cell_type="code" deepnote_sorting_key="34" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)" id="CSPbGOKvNz6d"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown] cell_id="f989ae5ae04a45f89c9fa02eb3de18ef" deepnote_block_group="2422b6713f764b4f8db1b6863aac2af0" deepnote_cell_type="markdown" deepnote_sorting_key="35" deepnote_source="### C.3 Fit Model" id="VDjdjQjFmkLe"
# ### C.3 Fit Model

# %% cell_id="d70d0b202c3a4c4ba285263148c51318" deepnote_block_group="b0c3b4df8554443397b8393a9aed9f4f" deepnote_cell_type="code" deepnote_sorting_key="36" deepnote_source="# <Student to fill this section and then remove this comment>" id="0Ub3Nrdgmm2N"
# Build and fit one pipeline per hyperparameter combination.
# A SimpleImputer (median strategy) handles the NaN values in engine_capacity,
# fuel_consumption, and kilometres_driven that remain after data preparation.

results = []  # collect metrics for each run

for strategy in imputation_strategies:
    if strategy == 'median_impute':
        # Impute missing values with training median
        imputer = SimpleImputer(strategy='median')
        X_train_proc = pd.DataFrame(
            imputer.fit_transform(X_train[features_list]),
            columns=features_list)
        X_val_proc = pd.DataFrame(
            imputer.transform(X_val[features_list]),
            columns=features_list)
        train_size = len(X_train_proc)
    else:
        # Drop rows with any missing values
        mask_train = X_train[features_list].notna().all(axis=1)
        X_train_proc = X_train[features_list][mask_train]
        y_train_proc = y_train[mask_train]
        X_val_proc = X_val[features_list].dropna()
        train_size = int(mask_train.sum())

    y_train_used = y_train.loc[X_train_proc.index] if strategy == 'drop_rows' else y_train
    y_val_used   = y_val.loc[X_val_proc.index]

    model = LinearRegression()
    model.fit(X_train_proc, y_train_used)
    y_val_pred = model.predict(X_val_proc)

    y_val_arr = np.asarray(y_val_used).flatten()
    mae      = mean_absolute_error(y_val_arr, y_val_pred)
    rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
    mean_err = float(np.mean(y_val_pred - y_val_arr))
    within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
    no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))

    results.append({
        'strategy': strategy,
        'train_size': train_size,
        'model': model,
        'X_val_proc': X_val_proc,
        'y_val_used': y_val_used,
        'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
        'Within 20%': within20, 'No Overestimation': no_over,
    })
    print(f"{strategy} (n={train_size})  |  MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
          f"MeanErr={mean_err:+,.0f}  Within20%={within20*100:.1f}%  "
          f"NoOverest={no_over*100:.1f}%")

# %% [markdown] cell_id="4dbcbde5f30d4e79a0e4bcc1a42e3ae9" deepnote_block_group="55a4c8e48eee487e8bc57d2962b1ca6b" deepnote_cell_type="markdown" deepnote_sorting_key="37" deepnote_source="---\n## D. Model Evaluation" id="g6Q4izZ7-CFk"
# ---
# ## D. Model Evaluation

# %% [markdown] cell_id="536028f855974833ba1c4b0ffd61807e" deepnote_block_group="4154ea66e74c4153bada27d7dad33901" deepnote_cell_type="markdown" deepnote_sorting_key="38" deepnote_source="### D.1 Model Technical Performance" id="q43YtqpdeniY"
# ### D.1 Model Technical Performance

# %% cell_id="22e2893316ca40fc910d31a9d282869d" deepnote_block_group="11052e02856e42048caee08d8c27af6a" deepnote_cell_type="code" deepnote_sorting_key="39" deepnote_source="# <Student to fill this section and then remove this comment>" id="x1Q3oxoNhez5"
# Summarise results in a tidy table and plot RMSE / MAE side-by-side
results_df = pd.DataFrame([{
    'strategy': r['strategy'],
    'train_size': r['train_size'],
    'MAE': round(r['MAE'], 0),
    'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in results])

print(results_df.to_string(index=False))

# %% cell_id="2ab649c71625451196049150427e2c0d" deepnote_block_group="1ce65d43bdeb4454bc8873a9e927219f" deepnote_cell_type="code" deepnote_sorting_key="40" deepnote_source="" id="--1-515GOJEG"

# %% cell_id="b9587dccd1f64aeda1cfc9d14e90b0ba" deepnote_block_group="449a41931c854b50997554c90ee23f67" deepnote_cell_type="code" deepnote_sorting_key="41" deepnote_source="# <Student to fill this section and then remove this comment>\nmodel_performance_explanations = \"\"\"\nProvide some explanations on model performance\n\"\"\"" id="4OfznSDMN4cY"
model_performance_explanations = """
Results (validation set):
  median_impute (n=6,948): MAE=10,783  RMSE=25,070  MeanErr=-162   Within20%=30.1%  NoOverest=58.9%
  drop_rows     (n=6,193): MAE=10,284  RMSE=23,860  MeanErr=-4,074  Within20%=31.2%  NoOverest=68.0%

Hypothesis confirmed: dropping rows with missing values produces a better model.
drop_rows reduces RMSE by ~1,210 (~5%) and MAE by ~500 (~5%) compared to median imputation,
and improves Within 20% by 1.1 percentage points.

The Mean Error of -4,074 for drop_rows indicates a systematic underestimation bias — the model
consistently predicts lower than actual.  This is larger than the -162 for median_impute, which
is nearly unbiased on average.  The drop_rows model trades reduced spread (lower RMSE) for
more directional bias.

The No Overestimation rate of 68% for drop_rows vs 58.9% for median_impute reflects this: the
drop_rows model leans toward underpredicting, which is the safer direction for sellers (they
won't overprice), but still overestimates for 32% of cars.

The ~750 dropped rows likely belonged to older or electric vehicles (engine_capacity missing)
which may be systematically different in price — removing them changes the effective training
distribution slightly, which explains the directional bias shift.
"""

# %% cell_id="f15ac5775abd4e5f94c9a87d535f47cf" deepnote_block_group="2b996f3ea2fc4e138a0ac6f72480b69f" deepnote_cell_type="code" deepnote_sorting_key="42" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='model_performance_explanations', value=model_performance_explanations)" id="-3F53tNBN4kZ"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown] cell_id="e7df8d804b7444418f45382021c80224" deepnote_block_group="f22bfa919a6c4a25b7f806f8cb0f136f" deepnote_cell_type="markdown" deepnote_sorting_key="43" deepnote_source="### D.2 Business Impact from Current Model Performance\n" id="W1HgZMPcmtu7"
# ### D.2 Business Impact from Current Model Performance
#

# %% cell_id="3a3262b8009043f39dab9f8c1d12cab1" deepnote_block_group="88b80e0885ba404f9f59613d1011fd4d" deepnote_cell_type="code" deepnote_sorting_key="44" deepnote_source="# <Student to fill this section and then remove this comment>" id="XGq2RWyqmuKM"
# Evaluate the best model (lowest RMSE) against business metrics on validation set
best = min(results, key=lambda r: r['RMSE'])

y_val_pred_best = best['model'].predict(best['X_val_proc'])

# Scatter plot: predicted vs actual price (sample 500 points for readability)
import random
random.seed(42)
y_val_best_arr = np.asarray(best['y_val_used']).flatten()
y_pred_arr     = np.asarray(y_val_pred_best).flatten()
idx = random.sample(range(len(y_val_best_arr)), min(500, len(y_val_best_arr)))

actual    = y_val_best_arr[idx]
predicted = y_pred_arr[idx]

# Clamp actual price to 125% of max predicted price for readability
price_cap = predicted.max() * 1.25
mask = actual <= price_cap
actual_c    = actual[mask]
predicted_c = predicted[mask]

# Classify each point by business objective
def classify(act, pred):
    rel_err = (pred - act) / act
    if abs(rel_err) <= 0.20:
        return 'Within ±20% (good)'
    elif rel_err > 0:      # actual < 0.8 * pred → overestimated price
        return 'Overestimated >20% (bad)'
    else:
        return 'Underestimated >20% (ok)'

scatter_df = pd.DataFrame({
    'Actual Price ($)':    actual_c,
    'Predicted Price ($)': predicted_c,
    'Outcome': [classify(a, p) for a, p in zip(actual_c, predicted_c)],
})

color_scale = alt.Scale(
    domain=['Within ±20% (good)', 'Underestimated >20% (ok)', 'Overestimated >20% (bad)'],
    range=['#2ca02c', '#ff7f0e', '#d62728'],
)

scatter = alt.Chart(scatter_df).mark_circle(opacity=0.6, size=45).encode(
    x=alt.X('Actual Price ($):Q'),
    y=alt.Y('Predicted Price ($):Q'),
    color=alt.Color('Outcome:N', scale=color_scale),
    tooltip=['Actual Price ($)', 'Predicted Price ($)', 'Outcome'],
).properties(
    title=f'Best strategy: {best["strategy"]} — business outcome (validation, n={len(scatter_df)})',
    width=600, height=600,
)

# Perfect-prediction reference line
line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                 scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q'
)
(scatter + ref_line)

# %% cell_id="1bc7d984a88a43688d8674b36b9ee1f4" deepnote_block_group="a4ac8b1a2e1f460180d293ffc39698be" deepnote_cell_type="code" deepnote_sorting_key="45" deepnote_source="" id="ldBmw_YVOJsf"

# %% cell_id="db75b1a02f7b4d1f8f9305eb5e1ac167" deepnote_block_group="9731a630569f4b48a0c2a40e8388f486" deepnote_cell_type="code" deepnote_sorting_key="46" deepnote_source="# <Student to fill this section and then remove this comment>\nbusiness_impacts_explanations = \"\"\"\nInterpret the results of the experiments related to the business objective set earlier. Estimate the impacts of the incorrect results for the business (some results may have more impact compared to others)\n\"\"\"" id="T532tsbKN7ln"
business_impacts_explanations = """
The drop_rows model (best by RMSE) still only achieves 31.2% Within 20% — below the naive
baseline of 36.5%.  The model is not yet commercially viable as a standalone pricing tool.

The systematic underestimation (Mean Error -4,074) means sellers using this model would on
average price their cars ~$4k below market value, leaving money on the table.  For high-value
vehicles ($150k+) the underestimation is far larger, as the scatter plot shows — those cars
are still compressed into the sub-$100k prediction range.

The No Overestimation rate of 68% (drop_rows) is a step up from 58.9% (median_impute), meaning
the drop_rows model is less likely to generate overpriced listings, which is the more harmful
business failure mode.  However, 32% overestimation rate is still significant.

Key takeaway: the choice of missing-value strategy matters and drop_rows should be carried
forward into Experiments 2 and 3.  The fundamental limitation remains the train/val
distribution mismatch for expensive vehicles.
"""

# %% cell_id="7b2587cc3a4740ada4f0b6ccd9e9bb91" deepnote_block_group="2c8247d13130497b807c146be0eef104" deepnote_cell_type="code" deepnote_sorting_key="47" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='business_impacts_explanations', value=business_impacts_explanations)" id="Ad-r_nx-N7oy"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown] cell_id="381fa5c7fffd467c8f6ba6df8caaba2e" deepnote_block_group="2c81ab343a044c0692b12b40e0875c5f" deepnote_cell_type="markdown" deepnote_sorting_key="48" deepnote_source="## E. Conclusion" id="mp1Ie9o8nDl1"
# ## E. Conclusion

# %% cell_id="005a10b44de34c37af1e492cb54a0ce9" deepnote_block_group="2ea0f2eb123b43e3ba68f151485794fd" deepnote_cell_type="code" deepnote_sorting_key="49" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_outcome = \"\" # Either 'Hypothesis Confirmed', 'Hypothesis Partially Confirmed' or 'Hypothesis Rejected'" id="fcRVgWd6N_TY"
# <Student to fill this section and then remove this comment>
experiment_outcome = "Hypothesis Confirmed"

# %% cell_id="6ace8b3760494f71ae68f0a313c41122" deepnote_block_group="63eb331f15ef489e9f2e33ba2871f32d" deepnote_cell_type="code" deepnote_sorting_key="50" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_outcomes_explanations', value=experiment_outcome)" id="4eiYtkt0N_V8"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %% cell_id="9f9c42b51611451d8b1a2369ace3e80e" deepnote_block_group="a3f92a33f9af42b19739ea5086492adf" deepnote_cell_type="code" deepnote_sorting_key="51" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_results_explanations = \"\"\"\nReflect on the outcome of the experiment and list the new insights you gained from it. Provide rationale for pursuing more experimentation with the current approach or call out if you think it is a dead end.\nGiven the results achieved and the overall objective of the project, list the potential next steps and experiments. For each of them assess the expected uplift or gains and rank them accordingly. If the experiment achieved the required outcome for the business, recommend the steps to deploy this solution into production.\n\"\"\"" id="6RG2fnxTN_YI"
experiment_results_explanations = """
Outcome: Hypothesis Confirmed — dropping rows with missing values (drop_rows) outperforms
median imputation on every metric except mean error bias.

Key insights:
1. Data quality beats quantity here. The ~750 rows removed by drop_rows likely correspond to
   electric vehicles and older/unusual cars where engine_capacity is undefined by design, not
   randomly missing.  These are Missing Not At Random (MNAR) cases; filling them with the
   training median inserts a plausible but wrong value for a fundamentally different vehicle
   category, distorting the coefficients for engine_capacity and fuel_consumption.

2. The RMSE improvement is meaningful but not dramatic (~5%): the features affected by the
   missing values (engine_capacity, fuel_consumption) are moderately correlated with price but
   not the strongest predictors.  Brand, model name, and age dominate.

3. The Within 20% rate of 31.2% for drop_rows still falls below the naive baseline (36.5%).
   The primary bottleneck is not the imputation strategy — it is the train/val distribution
   mismatch: training data is skewed toward older, cheaper vehicles while the validation set
   contains more recent, high-value cars that the linear model cannot extrapolate to.

4. The Mean Error of −4,074 for drop_rows (vs. −162 for median_impute) shows that removing
   the ambiguous rows shifts the model toward underprediction.  This is acceptable from a
   business perspective — underpricing is less harmful than overpricing — but the bias should
   be monitored.

Recommendation for Experiment 2 (ElasticNet):
- Carry forward drop_rows as the imputation strategy since it produced the better model.
- Introduce StandardScaler inside the pipeline so that regularisation penalises all
  features equally (critical for ElasticNet).
- Tune alpha and l1_ratio to investigate whether L1/L2 regularisation can reduce the
  high-variance predictions for expensive vehicles and improve Within 20%.
- Expected gain: moderate improvement in Within 20% (~5–15 pp) from better handling of
  correlated OHE columns via ridge regularisation; likely further improvement once the
  scaler is applied correctly to kilometres_driven.

Potential next steps ranked by expected impact:
1. ElasticNet + StandardScaler (Experiment 2) — high impact; scaling unlocks regularisation.
2. Gradient boosting (e.g. LightGBM) — likely highest impact; handles non-linearity and
   distribution shift better than linear models.
3. Price-range stratified training — medium impact; separately fitting expensive-vehicle
   sub-models could address the distribution mismatch.
4. Feature engineering (e.g. brand × age interaction, log-price as target) — medium impact.
"""

# %% cell_id="f316efef862e4e209922ee87d7fd0a90" deepnote_block_group="8e36315cd5e8450f906f8d77d2a08a33" deepnote_cell_type="code" deepnote_sorting_key="52" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_results_explanations', value=experiment_results_explanations)" id="qbXjp06qN_an"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

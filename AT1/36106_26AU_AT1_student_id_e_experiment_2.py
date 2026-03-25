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

# %% [markdown] cell_id="5cb7463bcc88404cb5285a0c5c2750a1" deepnote_block_group="40a2792f3732464baad417ff09d43e80" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Experiment Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Experiment Notebook**
#
#

# %% [markdown] cell_id="a122a7f8cd074bdca42a486401109faf" deepnote_block_group="fbc98460548649b4b26da830a85e8bce" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="fce36cc8c0a040ddbc70894377160aa2" deepnote_block_group="b41858ff9b6d4cbf86e5e7273cb98f6f" deepnote_cell_type="code" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" id="S8jFaNXqvV5W"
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

# %% [markdown] cell_id="1c3b640039414ba6bb3950bf904315c2" deepnote_block_group="b23878814bac4f6ab976589859cc8268" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information" id="WNUpX8nW8PzT"
# ---
# ## Student Information

# %% cell_id="1b1381f0dfeb47b9a8b04d4036c12d71" deepnote_block_group="dc134d6c5c214054b0c91d02a9c8851f" deepnote_cell_type="code" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" id="M3sAurDs8QgT"
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="57992bf5de854b89b829096d104d43ad" deepnote_block_group="e969eaf2fa19422c940a1f33f8b2cba7" deepnote_cell_type="code" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" id="JPhiKXcc8QpA"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="a7213c90b85a4e9995c27c7814be528e" deepnote_block_group="17aa7919144842bdb448d83f8192a1a8" deepnote_cell_type="code" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" id="frhpHjw_8RHw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="b9779d9bc85a4515b22a7db5ea607eb0" deepnote_block_group="9a07958926884ecfbc83cd28f615cbf0" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="9sOR4jtDCmeT"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="94644e57de12435b900d10b3a9e8954b" deepnote_block_group="b909a03aee1b400e8d1ba2ee37a048e0" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="89298f88fb7b47be8757b131627924f9" deepnote_block_group="0fefef6536ca46b69057a03853b6d86d" deepnote_cell_type="code" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" id="D79tb2V-lVpJ"
# No additional packages needed beyond sklearn

# %% [markdown] cell_id="4375a8eca5ad45ce80a94601b6c937ac" deepnote_block_group="4d16ed7602af44f58f5275311699011f" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="642577dac25948b0af55575917b95f96" deepnote_block_group="342b565495b44a059b95f1a296ce91fb" deepnote_cell_type="code" deepnote_sorting_key="11" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nimport pandas as pd\nimport altair as alt" id="GBEAwdncnlAx"
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown] cell_id="dbfd0fbbfda4400d98058236b55afd50" deepnote_block_group="bcccb33fac6f4b3ca25ef9b089164d48" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Experiment Description" id="4q1Bzcejvfpm"
# ---
# ## A. Experiment Description

# %% cell_id="d0a88f77c44c4c63b19f1de21758ce87" deepnote_block_group="5b73ce033ded46e48286655cd6d72ab0" deepnote_cell_type="code" deepnote_sorting_key="13" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nexperiment_id = \"2\"\nprint_tile(size=\"h1\", key='experiment_id', value=experiment_id)" id="2kA9PB4YNcOc"
# DO NOT MODIFY THE CODE IN THIS CELL
experiment_id = "2"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %% cell_id="77b9cb5cef1142a6810f30deb522520a" deepnote_block_group="97e3840fa15447b5bd201172f8317c28" deepnote_cell_type="code" deepnote_sorting_key="14" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_hypothesis = \"\"\"\nPresent the hypothesis you want to test, the question you want to answer or the insight you are seeking.\nExplain the reasons why you think it is worthwhile considering it\n\"\"\"" id="JLRy6rZpNcQe"
# <Student to fill this section and then remove this comment>
experiment_hypothesis = """

Hypothesis: ElasticNet regularisation (combining L1 and L2 penalties) will outperform plain OLS
on both RMSE and the "Within 20%" business metric by shrinking or zeroing out the many redundant
and noisy dummy-variable coefficients produced by the one-hot encoding of ~70 features.

Rationale from Experiment 1: OLS produced ~70 unconstrained coefficients, many from rare or
weakly predictive dummy categories (e.g. uncommon model names).  These inflate variance without
reducing bias.  ElasticNet's alpha parameter controls the total regularisation strength while
l1_ratio determines the L1/L2 mix — L1 drives sparse solutions (some coefficients exactly zero),
L2 stabilises correlated features.  Tuning both should identify the regularisation level that
best balances bias and variance for this dataset.
"""

# %% cell_id="2b4e647cea74442c8748b35879a737e9" deepnote_block_group="7e0f7599a1374111ab710695ba794401" deepnote_cell_type="code" deepnote_sorting_key="15" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_hypothesis', value=experiment_hypothesis)" id="0MGyBOfHNcSk"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %% cell_id="e3c4c35f029e499cb6c11c01c3a714c1" deepnote_block_group="264170a5cefd471fa2e6a6580118f653" deepnote_cell_type="code" deepnote_sorting_key="16" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_expectations = \"\"\"\nDetail what will be the expected outcome of the experiment. If possible, estimate the goal you are expecting.\nList the possible scenarios resulting from this experiment.\n\"\"\"" id="tzO3uh5gNcUu"
# <Student to fill this section and then remove this comment>
experiment_expectations = """
Expected outcome: A moderate alpha (e.g. 10–100) with mixed l1_ratio (0.3–0.7) will yield the
best validation RMSE and improve the "Within 20%" metric above the OLS result of 30.2%.

Possible scenarios:
1. ElasticNet improves both RMSE and Within 20% (expected): regularisation successfully reduces
   variance from noisy dummies; the model generalises better to the validation set.
2. ElasticNet improves RMSE but not Within 20%: same issue as OLS — lower average error but
   predictions still spread outside the ±20% band for expensive vehicles.
3. Very high alpha (strong regularisation) collapses all coefficients toward zero, making
   predictions degenerate toward the mean — similar to the DummyRegressor.
4. Very low alpha (weak regularisation) performs identically to OLS — no benefit.

Goal: beat OLS RMSE of 25,070 and Within 20% of 30.2%.
"""

# %% cell_id="70482723ef3e41dd9085f25960aa09ba" deepnote_block_group="3e8b8b346c4d480dade476bfc07a54b0" deepnote_cell_type="code" deepnote_sorting_key="17" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_expectations', value=experiment_expectations)" id="OjiYRSpXNcZW"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown] cell_id="699af9c19e0941189c329e1eac9b9657" deepnote_block_group="aed4bf9e22c6404b8e078b9f23aa5e4b" deepnote_cell_type="markdown" deepnote_sorting_key="18" deepnote_source="---\n## B. Feature Selection\n" id="_NCwQQFkU3v5"
# ---
# ## B. Feature Selection
#

# %% cell_id="52da6522e309433d88e17e288327261f" deepnote_block_group="dcd90ec05f26404598ac224a43969f86" deepnote_cell_type="code" deepnote_sorting_key="19" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load data\ntry:\n  X_train = pd.read_csv(at.folder_path / 'X_train.csv')\n  y_train = pd.read_csv(at.folder_path / 'y_train.csv')\n\n  X_val = pd.read_csv(at.folder_path / 'X_val.csv')\n  y_val = pd.read_csv(at.folder_path / 'y_val.csv')\n\n  X_test = pd.read_csv(at.folder_path / 'X_test.csv')\n  y_test = pd.read_csv(at.folder_path / 'y_test.csv')\nexcept Exception as e:\n  print(e)" id="NKgOzSn-w0eq"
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

# %% cell_id="9d4140cb0bd5471b8ddf5e7a12e53c6c" deepnote_block_group="759bea86b8c647f7a3a951f9b8b18782" deepnote_cell_type="code" deepnote_sorting_key="20" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeatures_list = []" id="zfC-DLKv4AuM"
features_list = list(X_train.columns)

# %% cell_id="2307f98ce145405f8a11baf7d20dcaaf" deepnote_block_group="7112f6fd74694b9baa4e849df5c0762c" deepnote_cell_type="code" deepnote_sorting_key="21" deepnote_source="" id="JjzKlCohOQLO"

# %% cell_id="33498cd0da894389985d521ecc880dfc" deepnote_block_group="b110b916f68b4be1b4db0df9ea74027a" deepnote_cell_type="code" deepnote_sorting_key="22" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_selection_explanations = \"\"\"\nProvide a rationale on why you are selected these features but also why you decided to remove other ones\n\"\"\"" id="ba0he6GRNqw6"
# <Student to fill this section and then remove this comment>
feature_selection_explanations = """
I use the same feature set as Experiment 1: all columns from the Preparation notebook's output CSVs
(continuous numerics + one-hot encoded categoricals). We want to compare experiment 1 results
to Elastic net without confounding the results by changing the feature set.

We did scale all feature in the preparation notebook except model age, so we also use 
a StandardScaler to ensure all features are appropriate for ElasticNet.
"""

# %% cell_id="9442963ec71d40ea958167cdd0334842" deepnote_block_group="615fbf455161474faca1189463aa8322" deepnote_cell_type="code" deepnote_sorting_key="23" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_explanations', value=feature_selection_explanations)" id="BBgXyumuNtJw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown] cell_id="193427f44b6d46a996e6fc946bedb829" deepnote_block_group="ef688d1ba4d04725b0539be9fdb4083d" deepnote_cell_type="markdown" deepnote_sorting_key="24" deepnote_source="---\n## C. Train Machine Learning Model" id="N8MNBrC4Zgz6"
# ---
# ## C. Train Machine Learning Model

# %% [markdown] cell_id="26a42f3a97494ecabf8b48e2eec9907d" deepnote_block_group="fd69799f57ea414b98baabb35bf64b73" deepnote_cell_type="markdown" deepnote_sorting_key="25" deepnote_source="### C.1 Import Algorithm\n\n" id="4_tQitOfeDXr"
# ### C.1 Import Algorithm
#
#

# %% cell_id="7e1d758e621c412c9d1e36f123580d2d" deepnote_block_group="e64bcea6c7f44076b95e1f29c9de6923" deepnote_cell_type="code" deepnote_sorting_key="26" deepnote_source="# <Student to fill this section and then remove this comment>" id="Mh6epkAThez5"
from sklearn.linear_model import ElasticNet
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
import numpy as np

# %% cell_id="ce9dbb2cb3fa4a07b4e119ba2f75dff2" deepnote_block_group="ae09bd730c984ca88caa4dcf98b33087" deepnote_cell_type="code" deepnote_sorting_key="27" deepnote_source="" id="f-JJu9xxOMib"

# %% cell_id="032591202bff491c982418d7c4130f42" deepnote_block_group="63e5781613f643348dc77077561559a5" deepnote_cell_type="code" deepnote_sorting_key="28" deepnote_source="# <Student to fill this section and then remove this comment>\nalgorithm_selection_explanations = \"\"\"\nProvide some explanations on why you believe this algorithm is a good fit\n\"\"\"" id="9zGCsesGNxTN"
# <Student to fill this section and then remove this comment>
algorithm_selection_explanations = """
Algorithm: ElasticNet Linear Regression (sklearn ElasticNet).

ElasticNet minimises: RSS + alpha * (l1_ratio * ||w||₁ + (1 - l1_ratio)/2 * ||w||₂²)

- L1 term (Lasso): drives sparse solutions — irrelevant dummy coefficients become exactly zero,
  effectively performing automatic feature selection from the ~70 one-hot columns.
- L2 term (Ridge): handles groups of correlated features (e.g. related car models or brands)
  by distributing the penalty across them rather than arbitrarily zeroing one.
- The mix (l1_ratio) lets us interpolate: l1_ratio=1.0 is pure Lasso, l1_ratio=0.0 is Ridge.

This is a natural follow-up to Experiment 1's OLS, adding regularisation without changing the
underlying linear model structure, so any performance difference is directly attributable to
regularisation rather than model class.
"""

# %% cell_id="c37ed1f363424a75a0082b64904e460b" deepnote_block_group="882e7739fb7b4470b00f135495e1133b" deepnote_cell_type="code" deepnote_sorting_key="29" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='algorithm_selection_explanations', value=algorithm_selection_explanations)" id="iEkT3HqoNxVp"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown] cell_id="efa8dc15439b4ea0b3ea76ceeebb5975" deepnote_block_group="03c14294052b411c8739a99482dc6c43" deepnote_cell_type="markdown" deepnote_sorting_key="30" deepnote_source="### C.2 Set Hyperparameters\n" id="0ks_MmM2mCfm"
# ### C.2 Set Hyperparameters
#

# %% cell_id="e1801f29c8cd4a3f8bdecb5ab8af4379" deepnote_block_group="e6a98c119b914b0db24c8fbf48801fd0" deepnote_cell_type="code" deepnote_sorting_key="31" deepnote_source="# <Student to fill this section and then remove this comment>" id="NUswpGVLmDXl"
# Grid of hyperparameter combinations to evaluate
alphas    = [0.1, 1.0, 10.0, 100.0]   # regularisation strength
l1_ratios = [0.0, 0.5, 1.0]           # 0.0=Ridge, 0.5=mix, 1.0=Lasso

# %% cell_id="65f98d2150fd43318923be9a250dcaae" deepnote_block_group="356a273a03cb4694b55ae7c87c83072b" deepnote_cell_type="code" deepnote_sorting_key="32" deepnote_source="" id="Y1MqjyPnOL6H"

# %% cell_id="0976e3fbb69640d2b185ca9ec16d2309" deepnote_block_group="16bb31b02fed4bbda823b2263593be95" deepnote_cell_type="code" deepnote_sorting_key="33" deepnote_source="# <Student to fill this section and then remove this comment>\nhyperparameters_selection_explanations = \"\"\"\nExplain why you are tuning these hyperparameters\n\"\"\"" id="xD8dH3eUNz33"
# <Student to fill this section and then remove this comment>
hyperparameters_selection_explanations = """
alpha (0.1, 1.0, 10.0, 100.0): Controls overall regularisation strength.
  - Too low → behaves like OLS (high variance, same result as Experiment 1).
  - Too high → all coefficients shrink to zero (predicts the mean, like DummyRegressor).
  - The log-spaced grid covers three orders of magnitude to identify the sweet spot.

l1_ratio (0.0, 0.5, 1.0): Controls the L1 vs L2 mix.
  - 0.0 (Ridge): shrinks all coefficients, keeps all features active — good for correlated dummies.
  - 1.0 (Lasso): zeros out weak features — good if many dummy columns are truly irrelevant.
  - 0.5 (mix): combines both properties — typically the most robust starting point.

Together these 12 combinations (4 × 3) map out the regularisation landscape from which the
best configuration is selected using the validation set.
"""

# %% cell_id="4b8d6e8b59d0485686a91e8725beb007" deepnote_block_group="ab935d67f41a4ead9b74827ada6c93e3" deepnote_cell_type="code" deepnote_sorting_key="34" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)" id="CSPbGOKvNz6d"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown] cell_id="4a9272997170489389eac37a22e544b0" deepnote_block_group="9705833bf41149a09b66b717fdfc429d" deepnote_cell_type="markdown" deepnote_sorting_key="35" deepnote_source="### C.3 Fit Model" id="VDjdjQjFmkLe"
# ### C.3 Fit Model

# %% cell_id="894a3cf79eab48e58016b5b2ae5b9181" deepnote_block_group="0d7b7f13bf4d44a9a14b81abd45a02c8" deepnote_cell_type="code" deepnote_sorting_key="36" deepnote_source="# <Student to fill this section and then remove this comment>" id="0Ub3Nrdgmm2N"
results = []

for alpha in alphas:
    for l1_ratio in l1_ratios:
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler',  StandardScaler()),
            ('model',   ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=5000)),
        ])
        pipeline.fit(X_train[features_list], y_train)
        y_val_pred = pipeline.predict(X_val[features_list])

        y_val_arr = np.asarray(y_val).flatten()
        mae      = mean_absolute_error(y_val_arr, y_val_pred)
        rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
        mean_err = float(np.mean(y_val_pred - y_val_arr))
        within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
        no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))
        n_zeros  = int(np.sum(np.abs(pipeline.named_steps['model'].coef_) < 1e-6))

        results.append({
            'alpha': alpha, 'l1_ratio': l1_ratio,
            'pipeline': pipeline,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
            'Zero Coefficients': n_zeros,
        })
        print(f"alpha={alpha:6.1f}  l1={l1_ratio:.1f}  "
              f"MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
              f"Within20%={within20*100:.1f}%  Zeros={n_zeros}")

# %% [markdown] cell_id="2b07745cb00542a5a1144cbea8c3dcb1" deepnote_block_group="2b198b12936e43288bbb626022390fad" deepnote_cell_type="markdown" deepnote_sorting_key="37" deepnote_source="---\n## D. Model Evaluation" id="g6Q4izZ7-CFk"
# ---
# ## D. Model Evaluation

# %% [markdown] cell_id="ac36d575eae94aea846bbb886a6e8473" deepnote_block_group="b4862270a3414e6d94260c5ce5557caa" deepnote_cell_type="markdown" deepnote_sorting_key="38" deepnote_source="### D.1 Model Technical Performance" id="q43YtqpdeniY"
# ### D.1 Model Technical Performance

# %% cell_id="30f5674e13ab43d5a30c5cd20036d5b3" deepnote_block_group="13f7c1ae1b34470b92705b40ef19e0ec" deepnote_cell_type="code" deepnote_sorting_key="39" deepnote_source="# <Student to fill this section and then remove this comment>" id="x1Q3oxoNhez5"
# Summary table sorted by RMSE
results_df = pd.DataFrame([{
    'alpha': r['alpha'], 'l1_ratio': r['l1_ratio'],
    'MAE': round(r['MAE'], 0), 'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
    'Zero Coefficients': r['Zero Coefficients'],
} for r in results]).sort_values('RMSE')
print(results_df.to_string(index=False))

# Heatmap: RMSE by alpha and l1_ratio
heatmap_data = pd.DataFrame([{
    'alpha': str(r['alpha']), 'l1_ratio': str(r['l1_ratio']), 'RMSE': round(r['RMSE'], 0)
} for r in results])

heatmap = alt.Chart(heatmap_data).mark_rect().encode(
    x=alt.X('l1_ratio:N', title='l1_ratio (0=Ridge, 1=Lasso)'),
    y=alt.Y('alpha:N', title='alpha'),
    color=alt.Color('RMSE:Q', scale=alt.Scale(scheme='blues', reverse=True), title='RMSE ($)'),
    tooltip=['alpha', 'l1_ratio', 'RMSE'],
).properties(title='ElasticNet: Validation RMSE by alpha and l1_ratio', width=300, height=200)

heatmap

# %% cell_id="6cf4127557d041db904663684fec7a15" deepnote_block_group="80cc2520196448089bc443b51aa449c1" deepnote_cell_type="code" deepnote_sorting_key="40" deepnote_source="" id="--1-515GOJEG"

# %% cell_id="f8dae15d6d4d419c9078dc7cc48fc8e6" deepnote_block_group="76299fd71a2743b39eeb8b04e75e1412" deepnote_cell_type="code" deepnote_sorting_key="41" deepnote_source="# <Student to fill this section and then remove this comment>\nmodel_performance_explanations = \"\"\"\nProvide some explanations on model performance\n\"\"\"" id="4OfznSDMN4cY"
# <Student to fill this section and then remove this comment>
model_performance_explanations = """
Results summary (validation set, 12 combinations):

  alpha=0.1,  l1=0.0 (Ridge):  MAE=10,754  RMSE=25,426  Within20%=54.4%  NoOverest=72.0%
  alpha=0.1,  l1=0.5:          MAE=10,781  RMSE=25,250  Within20%=54.5%  NoOverest=71.5%
  alpha=0.1,  l1=1.0 (Lasso):  MAE=10,780  RMSE=25,071  Within20%=54.0%  NoOverest=71.2%  Zeros=2
  alpha=1.0,  l1=0.0 (Ridge):  MAE=10,981  RMSE=27,776  Within20%=57.4%  NoOverest=84.9%  ← best Within20%
  alpha=1.0,  l1=0.5:          MAE=10,698  RMSE=26,608  Within20%=57.0%  NoOverest=77.9%
  alpha=1.0,  l1=1.0 (Lasso):  MAE=10,779  RMSE=25,071  Within20%=54.1%  NoOverest=71.3%  Zeros=6
  alpha=10.0, l1=0.0 (Ridge):  MAE=15,633  RMSE=33,786  Within20%=44.9%  NoOverest=96.4%
  alpha=10.0, l1=0.5:          MAE=14,072  RMSE=32,090  Within20%=51.2%  NoOverest=95.0%
  alpha=10.0, l1=1.0 (Lasso):  MAE=10,783  RMSE=25,084  Within20%=53.8%  NoOverest=71.1%  Zeros=9
  alpha=100.0, l1=0.0 (Ridge): MAE=17,977  RMSE=36,187  Within20%=37.2%  NoOverest=95.8%
  alpha=100.0, l1=0.5:         MAE=17,657  RMSE=35,866  Within20%=38.0%  NoOverest=96.2%
  alpha=100.0, l1=1.0 (Lasso): MAE=10,848  RMSE=25,279  Within20%=52.9%  NoOverest=71.2%  Zeros=38

Three distinct behaviours emerged:

1. Lasso (l1_ratio=1.0): RMSE stays locked at ~25,071 regardless of alpha; only the number
   of zeroed coefficients changes (2 → 38).  The L1 penalty removes genuinely irrelevant
   dummies but the remaining coefficients compensate, leaving predictions almost identical to
   OLS.  The Within 20% improvement (~54%) vs OLS (30.2%) comes entirely from the StandardScaler
   added to the pipeline, not from the L1 penalty itself.

2. Ridge (l1_ratio=0.0): RMSE degrades as alpha increases (predictions shrink toward the mean),
   but Within 20% first improves (alpha=1 → 57.4%) then collapses back toward DummyRegressor
   behaviour (alpha=100 → 37.2%, NoOverest=95.8%).  Alpha=1 is the sweet spot where Ridge
   shrinks extreme predictions just enough to improve coverage without losing all signal.

3. Mixed (l1_ratio=0.5): intermediate behaviour tracking between the two extremes.

Best by Within 20%: alpha=1.0, l1_ratio=0.0 (Ridge) — 57.4%, up from 30.2% in OLS.
Best by RMSE: alpha=0.1, l1_ratio=1.0 (Lasso) — RMSE=25,071 (same as OLS).

The large Within 20% gain is primarily attributable to the StandardScaler equalising the
feature scales before regularisation, which constrained the extreme coefficient magnitudes
that caused OLS to produce wildly wrong predictions for expensive vehicles.
"""

# %% cell_id="8c91b4ad917a4870bfc6be10960f5aa7" deepnote_block_group="647a4c5538e8488d9d0ee7606848ac5e" deepnote_cell_type="code" deepnote_sorting_key="42" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='model_performance_explanations', value=model_performance_explanations)" id="-3F53tNBN4kZ"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown] cell_id="6bda25acdf8f406ea13169fb8c6a32d4" deepnote_block_group="7d1f73c3c954423e8dd688c7245f8ce4" deepnote_cell_type="markdown" deepnote_sorting_key="43" deepnote_source="### D.2 Business Impact from Current Model Performance\n" id="W1HgZMPcmtu7"
# ### D.2 Business Impact from Current Model Performance
#

# %% cell_id="8a2e537c6c894af39a47f42870245a63" deepnote_block_group="4e3f37484f114e90b62b6f21ea23e5a4" deepnote_cell_type="code" deepnote_sorting_key="44" deepnote_source="# <Student to fill this section and then remove this comment>" id="XGq2RWyqmuKM"
# Best model by Within 20% (business metric)
best = max(results, key=lambda r: r['Within 20%'])
best_pipeline = best['pipeline']
y_val_pred_best = best_pipeline.predict(X_val[features_list])
y_val_arr = np.asarray(y_val).flatten()

print(f"Best (Within 20%): alpha={best['alpha']}, l1_ratio={best['l1_ratio']}")
print(f"  RMSE={best['RMSE']:,.0f}  MAE={best['MAE']:,.0f}  "
      f"Within20%={best['Within 20%']*100:.1f}%  NoOverest={best['No Overestimation']*100:.1f}%")

# Scatter: predicted vs actual for best model, business-outcome colouring
import random; random.seed(42)
y_pred_arr = np.asarray(y_val_pred_best).flatten()
idx = random.sample(range(len(y_val_arr)), min(500, len(y_val_arr)))

actual    = y_val_arr[idx]
predicted = y_pred_arr[idx]

# Clamp actual price to 125% of max predicted for readability
price_cap = predicted.max() * 1.25
mask = actual <= price_cap
actual_c    = actual[mask]
predicted_c = predicted[mask]

def classify(act, pred):
    rel_err = abs(pred - act) / act
    if rel_err <= 0.20:
        return 'Within ±20% (good)'
    elif act < pred * 0.8:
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
    title=f'Best ElasticNet (alpha={best["alpha"]}, l1_ratio={best["l1_ratio"]}) — business outcome (validation, n={len(scatter_df)})',
    width=600, height=525,
)

line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                 scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q')
(scatter + ref_line)

# %% cell_id="372eae5ca80a43f4860dedc256ed137d" deepnote_block_group="be81618fe2e046aaad953f88feff386e" deepnote_cell_type="code" deepnote_sorting_key="45" deepnote_source="" id="ldBmw_YVOJsf"

# %% cell_id="1862362cd1924ca58724281a4aa01836" deepnote_block_group="fcdeb8d2b8134f9cb0ee344066b14f15" deepnote_cell_type="code" deepnote_sorting_key="46" deepnote_source="# <Student to fill this section and then remove this comment>\nbusiness_impacts_explanations = \"\"\"\nInterpret the results of the experiments related to the business objective set earlier. Estimate the impacts of the incorrect results for the business (some results may have more impact compared to others)\n\"\"\"" id="T532tsbKN7ln"
# <Student to fill this section and then remove this comment>
business_impacts_explanations = """
Best model selected by the business metric (Within 20%): alpha=1.0, l1_ratio=0.0 (Ridge).
  Within 20% = 57.4%,  No Overestimation = 84.9%,  RMSE = 27,776

Compared to prior models:
  DummyRegressor (baseline): Within20%=36.5%,  NoOverest=95.7%
  OLS Exp.1 (drop_rows):     Within20%=31.2%,  NoOverest=68.0%
  Ridge alpha=1 (this exp):  Within20%=57.4%,  NoOverest=84.9%  ← best overall

The Ridge model represents a genuine improvement for the business use case.  More than half
of all valuations now fall within ±20% of the true price — nearly double the OLS result and
well above the dummy baseline.  The "No Overestimation" rate of 84.9% reduces the risk of
overpriced listings that could sit unsold on the platform.

Trade-off: the RMSE is 27,776 — higher than the Lasso model (25,071) because Ridge
deliberately allows a small upward bias on expensive cars (shrinking extreme predictions
toward the mean) to keep more valuations in the ±20% band.  From a business standpoint
this is the right trade-off: RMSE optimises for average dollar error while Within 20%
optimises for the fraction of correctly priced listings.

The model still fails for ~43% of valuations.  High-value vehicles remain the main problem:
the scatter plot shows predicted prices compressed below the true price for expensive cars —
the model cannot extrapolate beyond the price range well-represented in training data.

The remaining gap is largely a data collection problem (training skewed toward older, cheaper
cars) that no regularisation strategy can fully fix.  A non-linear model (Experiment 3) that
can leverage local structure in feature space may handle this better.
"""

# %% cell_id="db5f0d56b1cd46b08969f448fa85caed" deepnote_block_group="db6209c56d1f48c99184ec704954bc19" deepnote_cell_type="code" deepnote_sorting_key="47" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='business_impacts_explanations', value=business_impacts_explanations)" id="Ad-r_nx-N7oy"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown] cell_id="f61b3fa81fd149b7896c5b7081c476f2" deepnote_block_group="05a7fd8556f44aa9863a105aa1611f72" deepnote_cell_type="markdown" deepnote_sorting_key="48" deepnote_source="## E. Conclusion" id="mp1Ie9o8nDl1"
# ## E. Conclusion

# %% cell_id="5ee77e8a6d3842a9a194edc67a69bc17" deepnote_block_group="c2834edb04f24fb2bd25259bdbc77f39" deepnote_cell_type="code" deepnote_sorting_key="49" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_outcome = \"\" # Either 'Hypothesis Confirmed', 'Hypothesis Partially Confirmed' or 'Hypothesis Rejected'" id="fcRVgWd6N_TY"
# <Student to fill this section and then remove this comment>
experiment_outcome = "Hypothesis Partially Confirmed"

# %% cell_id="cb9cf7192e704b45be9b1b8e60adbdb3" deepnote_block_group="547a628c153c4d62babded01af142630" deepnote_cell_type="code" deepnote_sorting_key="50" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_outcomes_explanations', value=experiment_outcome)" id="4eiYtkt0N_V8"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %% cell_id="8468da8fa25048cea810e839580043d6" deepnote_block_group="1ef45bb6b9414085a51c90a8c14bb66b" deepnote_cell_type="code" deepnote_sorting_key="51" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_results_explanations = \"\"\"\nReflect on the outcome of the experiment and list the new insights you gained from it. Provide rationale for pursuing more experimentation with the current approach or call out if you think it is a dead end.\nGiven the results achieved and the overall objective of the project, list the potential next steps and experiments. For each of them assess the expected uplift or gains and rank them accordingly. If the experiment achieved the required outcome for the business, recommend the steps to deploy this solution into production.\n\"\"\"" id="6RG2fnxTN_YI"
# <Student to fill this section and then remove this comment>
experiment_results_explanations = """
Key insights from Experiment 2:

1. The largest performance gain came from adding StandardScaler to the pipeline, not from
   the regularisation penalty itself.  OLS (Experiment 1) was run without scaling; the
   Within 20% jumped from 30.2% to ~54% even at near-zero regularisation (alpha=0.1, Lasso).
   This confirms that unequal feature scales were distorting OLS coefficient magnitudes and
   causing extreme predictions.  Future experiments should always scale before fitting a
   linear model.

2. Ridge (l1_ratio=0.0, alpha=1.0) gave the best business result (Within 20% = 57.4%).
   It smooths out extreme coefficients for correlated dummy columns without zeroing them,
   which is appropriate since many brand/model dummies share predictive information.

3. Lasso (l1_ratio=1.0) is insensitive to alpha — RMSE stays near 25,071 and Within 20%
   near 54% across all alpha values.  With only 38 coefficients zeroed even at alpha=100,
   the one-hot dummy matrix is not sparse enough for Lasso to find a meaningfully different
   solution.

4. Very high Ridge alpha (10, 100) collapses back toward the DummyRegressor — confirming
   that excessive regularisation removes the signal along with the noise.

Remaining limitation: the train/validation distribution mismatch persists.  Cars above
$100k are still systematically underestimated.  No linear model can extrapolate beyond the
price range seen during training.

Next step — Experiment 3: KNN Regression (n_neighbors, p).
KNN finds the k most similar cars in the training set and averages their prices.  If a
small number of high-value training examples exist near expensive validation cars in
feature space, KNN can leverage them directly without needing to fit a global linear
relationship.  The pipeline from Experiment 2 (imputer + scaler) will be reused since KNN
is equally sensitive to feature scale.  Tuning n_neighbors and the Minkowski distance
exponent p will determine the optimal neighbourhood definition.
"""

# %% cell_id="17a0e6774f8c4009962265a16bab7358" deepnote_block_group="e7fdff5f9d3349de9730b5c6c95b4062" deepnote_cell_type="code" deepnote_sorting_key="52" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_results_explanations', value=experiment_results_explanations)" id="qbXjp06qN_an"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
# ---

# %% [markdown] cell_id="8a8c3404e13344ce8b3bc662c3640045" deepnote_block_group="bcaa5ce180fc4eef9c7a831f105eb8b0" deepnote_cell_type="markdown" deepnote_sorting_key="0" deepnote_source="# **Experiment Notebook**\n\n" id="uQ6wc2HE0pke"
# # **Experiment Notebook**
#
#

# %% [markdown] cell_id="087d6aee7659488b9c668bd62bbeeba3" deepnote_block_group="185273779c09416b8c0800e9aabc2703" deepnote_cell_type="markdown" deepnote_sorting_key="1" deepnote_source="---\n## Setup Environment" id="KFVpE17Ahezu"
# ---
# ## Setup Environment

# %% cell_id="a9750188fc934f8d8cf20fc6652734cc" deepnote_block_group="f6d552b314674df3868d98c878170cb2" deepnote_cell_type="code" deepnote_sorting_key="2" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n!pip install -q utstd\n\nfrom utstd.folders import *\nfrom utstd.ipyrenders import *\n\nat = AtFolder(\n    course_code=36106,\n    assignment=\"AT1\",\n)\nat.run()\n\nimport warnings\nwarnings.simplefilter(action='ignore')" id="S8jFaNXqvV5W"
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

# %% [markdown] cell_id="1eccc56020bc445ab90fa5aa38a23a2c" deepnote_block_group="90b8d3c91bd140ffb1827ed7158bdcdb" deepnote_cell_type="markdown" deepnote_sorting_key="3" deepnote_source="---\n## Student Information" id="WNUpX8nW8PzT"
# ---
# ## Student Information

# %% cell_id="4c3023c9ebe846f8a5ab54cd35b19f36" deepnote_block_group="4eb7ed04e3a5454598ef77d6464aefb0" deepnote_cell_type="code" deepnote_sorting_key="4" deepnote_source="# <Student to fill this section and then remove this comment>\nstudent_name = \"\"\nstudent_id = \"\"" id="M3sAurDs8QgT"
# <Student to fill this section and then remove this comment>
student_name = "Christopher Özbek"
student_id = "26239780"

# %% cell_id="7a295e7cf63e4a0e8283d88915e396dc" deepnote_block_group="6204a52da5c74e8ca3580a440da00770" deepnote_cell_type="code" deepnote_sorting_key="5" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_name', value=student_name)" id="JPhiKXcc8QpA"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_name', value=student_name)

# %% cell_id="a5d3c602db6449728b83f231ee72c1c7" deepnote_block_group="28b1b0975778422a8ba2aa5ef86991ef" deepnote_cell_type="code" deepnote_sorting_key="6" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h1\", key='student_id', value=student_id)" id="frhpHjw_8RHw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h1", key='student_id', value=student_id)

# %% [markdown] cell_id="d123ed682daf424397eff041e806a21c" deepnote_block_group="99512f6bc9394467bc8574a4ee8d4260" deepnote_cell_type="markdown" deepnote_sorting_key="7" deepnote_source="---\n## 0. Python Packages" id="9sOR4jtDCmeT"
# ---
# ## 0. Python Packages

# %% [markdown] cell_id="46d8b23ebf1c4687855dd97433b384c0" deepnote_block_group="13ef1b909a8a4395921b4e5dc724c918" deepnote_cell_type="markdown" deepnote_sorting_key="8" deepnote_source="### 0.a Install Additional Packages\n\n> If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`" id="CgTrMfyylVLf"
# ### 0.a Install Additional Packages
#
# > If you are using additional packages, you need to install them here using the command: `! pip install <package_name>`

# %% cell_id="26afe83d9f3e46339cb2fe11c4c11a81" deepnote_block_group="ec8fa73ced0743188d246d1c72726c38" deepnote_cell_type="code" deepnote_sorting_key="9" deepnote_source="# <Student to fill this section and then remove this comment>" id="D79tb2V-lVpJ"
# <Student to fill this section and then remove this comment>

# %% [markdown] cell_id="e22f67653bf84b1e9a3646512249081b" deepnote_block_group="8a2108c3b1a64e13b60edd95e671ccf8" deepnote_cell_type="markdown" deepnote_sorting_key="10" deepnote_source="### 0.b Import Packages" id="mXFKfa2tp1ch"
# ### 0.b Import Packages

# %% cell_id="79721220227d4c70bcb2355efd27e40d" deepnote_block_group="256a58af2d864c24a3f40792fe5fc29b" deepnote_cell_type="code" deepnote_sorting_key="11" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nimport pandas as pd\nimport altair as alt" id="GBEAwdncnlAx"
# DO NOT MODIFY THE CODE IN THIS CELL
import pandas as pd
import altair as alt

# %% [markdown] cell_id="d1744a9546394f31983f9f53f2a87afd" deepnote_block_group="94b7a0e50cee4671a7f1d1981b728f36" deepnote_cell_type="markdown" deepnote_sorting_key="12" deepnote_source="---\n## A. Experiment Description" id="4q1Bzcejvfpm"
# ---
# ## A. Experiment Description

# %% cell_id="a47c7cfa8f9d481c977676f1f1dc11fc" deepnote_block_group="e1f62bfc38ea49588a4e45dc2142ea78" deepnote_cell_type="code" deepnote_sorting_key="13" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nexperiment_id = \"3\"\nprint_tile(size=\"h1\", key='experiment_id', value=experiment_id)" id="2kA9PB4YNcOc"
# DO NOT MODIFY THE CODE IN THIS CELL
experiment_id = "3"
print_tile(size="h1", key='experiment_id', value=experiment_id)

# %% cell_id="66e99b6acb094550bded80f6dc4693eb" deepnote_block_group="0bf789b043ba4d6e95e1bd75f607aa5f" deepnote_cell_type="code" deepnote_sorting_key="14" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_hypothesis = \"\"\"\nPresent the hypothesis you want to test, the question you want to answer or the insight you are seeking.\nExplain the reasons why you think it is worthwhile considering it\n\"\"\"" id="JLRy6rZpNcQe"
experiment_hypothesis = """
Hypothesis: KNN regression will perform worse than ElasticNet for this dataset because its
predictions are bounded by the price range of similar cars seen during training.

In Experiments 1 and 2 we found the validation set contains newer and more expensive vehicles
than the training set. A linear model at least extrapolates via learned coefficients -- it
can predict prices above the training maximum if the feature values point that way. KNN
cannot do this. It strictly returns a weighted average of the k nearest training examples,
so if an expensive validation car (say a 2024 luxury SUV) has no close neighbours in the
training data, KNN will pull the prediction toward whatever cheaper cars happen to be nearby.
The newer the model or the rarer the brand, the worse this gets.

This makes KNN a useful test of whether local similarity is helpful or harmful given the
train/val distribution gap we already identified.
"""

# %% cell_id="9f5b98dfc2f940d8a6967d168a53b52c" deepnote_block_group="930229f344054250a2fcb7c51770e61b" deepnote_cell_type="code" deepnote_sorting_key="15" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_hypothesis', value=experiment_hypothesis)" id="0MGyBOfHNcSk"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_hypothesis', value=experiment_hypothesis)

# %% cell_id="231e6b19a8e44ffaa2a6afe5eb972cb7" deepnote_block_group="a0fe9049b8e84927a847315334923587" deepnote_cell_type="code" deepnote_sorting_key="16" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_expectations = \"\"\"\nDetail what will be the expected outcome of the experiment. If possible, estimate the goal you are expecting.\nList the possible scenarios resulting from this experiment.\n\"\"\"" id="tzO3uh5gNcUu"
experiment_expectations = """
Expected outcome: KNN will do reasonably well on mid-range cars where training data is dense,
but will underestimate expensive and newer vehicles, producing a lower Within 20% than the
Ridge model from Experiment 2 (57.4%).

Possible outcomes:
1. KNN performs worse than Ridge (expected): distribution mismatch means expensive validation
   cars have no close neighbours, so the prediction gets pulled toward cheaper training cars.
   The more unique a model or brand in the validation set, the bigger the error.
2. KNN performs similarly to Ridge: the one-hot encoded feature space happens to place
   expensive validation cars close enough to expensive training cars that averaging works.
3. Small k overfits to individual noisy prices while large k converges to a regional average.
   Neither extreme is likely to beat ElasticNet.

The main question is whether distance weighting helps at all, or whether the nearest
neighbours for out-of-distribution cars are simply too dissimilar to give useful prices.
"""

# %% cell_id="ed4d8997d06242ec87507209070cc5a4" deepnote_block_group="c6b2fbadbab0466e85109ba070631122" deepnote_cell_type="code" deepnote_sorting_key="17" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='experiment_expectations', value=experiment_expectations)" id="OjiYRSpXNcZW"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='experiment_expectations', value=experiment_expectations)

# %% [markdown] cell_id="b46f90d924c0445ea16d5faa97a9e040" deepnote_block_group="0ba8fce0ed554443bb3db3091a31fe0a" deepnote_cell_type="markdown" deepnote_sorting_key="18" deepnote_source="---\n## B. Feature Selection\n" id="_NCwQQFkU3v5"
# ---
# ## B. Feature Selection
#

# %% cell_id="6a822dd7026943d8a568ffcd9649cb00" deepnote_block_group="c19d5d44ee3843e58dc738edba076a31" deepnote_cell_type="code" deepnote_sorting_key="19" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\n# Load data\ntry:\n  X_train = pd.read_csv(at.folder_path / 'X_train.csv')\n  y_train = pd.read_csv(at.folder_path / 'y_train.csv')\n\n  X_val = pd.read_csv(at.folder_path / 'X_val.csv')\n  y_val = pd.read_csv(at.folder_path / 'y_val.csv')\n\n  X_test = pd.read_csv(at.folder_path / 'X_test.csv')\n  y_test = pd.read_csv(at.folder_path / 'y_test.csv')\nexcept Exception as e:\n  print(e)" id="NKgOzSn-w0eq"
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

# %% cell_id="203c9888ed1c4d3ebb8da7cf3dc71585" deepnote_block_group="ecc10fd76ce4484a9aae17f4629e2e0c" deepnote_cell_type="code" deepnote_sorting_key="20" deepnote_source="# <Student to fill this section and then remove this comment>\n\nfeatures_list = []" id="zfC-DLKv4AuM"
features_list = list(X_train.columns)

# %% cell_id="95bf718790db4f1e908268ca775098f8" deepnote_block_group="42564156415949ca9e9144e1e3db6550" deepnote_cell_type="code" deepnote_sorting_key="21" deepnote_source="" id="JjzKlCohOQLO"

# %% cell_id="16bac865d2ee4301a73c2d28392ecf83" deepnote_block_group="24fa773f3f0c4c0e8f7d65bc9d03ef0c" deepnote_cell_type="code" deepnote_sorting_key="22" deepnote_source="# <Student to fill this section and then remove this comment>\nfeature_selection_explanations = \"\"\"\nProvide a rationale on why you are selected these features but also why you decided to remove other ones\n\"\"\"" id="ba0he6GRNqw6"
feature_selection_explanations = """
Same feature set as Experiments 1 and 2. Keeping the features identical allows a direct
comparison of model class performance without confounding from feature differences.

One thing to note for KNN specifically: distance calculations are sensitive to feature scale.
The StandardScaler in the pipeline is essential here -- without it, age_at_sale would dominate
the distance metric simply because its range is much larger than the binary dummy columns.
With scaling, brand, model, fuel type and age all contribute roughly equally to how similar
two cars are considered to be.
"""

# %% cell_id="f424423de03b4c4a8a13da68e0020d46" deepnote_block_group="30ccb813180044afb34315265ad92d6c" deepnote_cell_type="code" deepnote_sorting_key="23" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='feature_selection_explanations', value=feature_selection_explanations)" id="BBgXyumuNtJw"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='feature_selection_explanations', value=feature_selection_explanations)

# %% [markdown] cell_id="a2bc7653d5b445ad897f8f456a863f5f" deepnote_block_group="68f88b46f6e4408996d73be4fa270621" deepnote_cell_type="markdown" deepnote_sorting_key="24" deepnote_source="---\n## C. Train Machine Learning Model" id="N8MNBrC4Zgz6"
# ---
# ## C. Train Machine Learning Model

# %% [markdown] cell_id="422bfd93231d46038daaa9657bfd0094" deepnote_block_group="366748d39c2548d491514fd08caf982d" deepnote_cell_type="markdown" deepnote_sorting_key="25" deepnote_source="### C.1 Import Algorithm\n\n" id="4_tQitOfeDXr"
# ### C.1 Import Algorithm
#
#

# %% cell_id="b0ab3144da294e03940cfd502d009da6" deepnote_block_group="b4e34539bd72483c9b13706136277672" deepnote_cell_type="code" deepnote_sorting_key="26" deepnote_source="# <Student to fill this section and then remove this comment>" id="Mh6epkAThez5"
from sklearn.neighbors import KNeighborsRegressor
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
import numpy as np

# %% cell_id="c809f6ff2bfd414195e7e63dbc8d13d2" deepnote_block_group="4a9a83b8a79a4490887df035ca49168b" deepnote_cell_type="code" deepnote_sorting_key="27" deepnote_source="" id="f-JJu9xxOMib"

# %% cell_id="5c182bcc8f1244df8da2d7759ed1611c" deepnote_block_group="2227f91a18204c7db6f55f3288ed5b59" deepnote_cell_type="code" deepnote_sorting_key="28" deepnote_source="# <Student to fill this section and then remove this comment>\nalgorithm_selection_explanations = \"\"\"\nProvide some explanations on why you believe this algorithm is a good fit\n\"\"\"" id="9zGCsesGNxTN"
algorithm_selection_explanations = """
Algorithm: K-Nearest Neighbours Regression (KNeighborsRegressor).

KNN predicts the price of a car by finding the k most similar cars in the training set
(by Euclidean distance in scaled feature space) and averaging their prices, optionally
weighting closer neighbours more heavily.

It is a natural algorithm to try after linear models because it makes no assumptions about
the shape of the relationship between features and price. A linear model fits one global
function; KNN adapts locally -- in theory, a 2024 Mercedes should be priced based on other
recent Mercedes listings, not averaged over the whole dataset.

However, as noted in the hypothesis, this local behaviour is only useful if similar training
examples actually exist nearby. If they don't, KNN is stuck averaging whatever happens to
be the least-dissimilar cars in the training set.

The pipeline reuses the same imputer and scaler as Experiment 2, so any difference in
results is attributable to the model, not the preprocessing.
"""

# %% cell_id="f81cb1652db44c72bad8097479344d0e" deepnote_block_group="93c890e26ecc4e108bf2acbe965f80ee" deepnote_cell_type="code" deepnote_sorting_key="29" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='algorithm_selection_explanations', value=algorithm_selection_explanations)" id="iEkT3HqoNxVp"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='algorithm_selection_explanations', value=algorithm_selection_explanations)

# %% [markdown] cell_id="1dfcc7df1c7a47cb8670c1fa90deea77" deepnote_block_group="433e5b8280694d98a18f7e6ecafd45a1" deepnote_cell_type="markdown" deepnote_sorting_key="30" deepnote_source="### C.2 Set Hyperparameters\n" id="0ks_MmM2mCfm"
# ### C.2 Set Hyperparameters
#

# %% cell_id="9b73c4f3111a43f48036bc68ca87cc8e" deepnote_block_group="9a603cd9ac96453987529f1f5fbdbfa8" deepnote_cell_type="code" deepnote_sorting_key="31" deepnote_source="# <Student to fill this section and then remove this comment>" id="NUswpGVLmDXl"
# Hyperparameter grid
n_neighbors_list = [3, 5, 10, 20, 50]
weights_list     = ['uniform', 'distance']

# %% cell_id="e83e9e0ac1cb439584a05fba8aaccc96" deepnote_block_group="d016bb66712e4d16a230234de1e558ce" deepnote_cell_type="code" deepnote_sorting_key="32" deepnote_source="" id="Y1MqjyPnOL6H"

# %% cell_id="bd0ab689b465441eb752078e15ba867a" deepnote_block_group="d533279584e843a5bbcdaefafd169cd5" deepnote_cell_type="code" deepnote_sorting_key="33" deepnote_source="# <Student to fill this section and then remove this comment>\nhyperparameters_selection_explanations = \"\"\"\nExplain why you are tuning these hyperparameters\n\"\"\"" id="xD8dH3eUNz33"
hyperparameters_selection_explanations = """
n_neighbors (3, 5, 10, 20, 50): controls how many training cars are used for each prediction.
A small k gives very local, high-variance predictions -- sensitive to individual noisy prices.
A large k averages over many cars and loses the local structure we are hoping KNN provides.
The range from 3 to 50 should cover both extremes and help identify the sweet spot.

weights ('uniform', 'distance'): uniform gives all k neighbours equal weight; distance weights
each neighbour inversely by how far away it is. If the nearest neighbour is a very similar
car, distance weighting should amplify that signal. If the nearest neighbours are all quite
dissimilar (which is the problem we expect for expensive cars), it probably won't help much.
"""

# %% cell_id="31afcb30b7dd435ab8cddb649ec1cbcb" deepnote_block_group="2d6f30f81caa4312a583e46a2afdb5af" deepnote_cell_type="code" deepnote_sorting_key="34" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)" id="CSPbGOKvNz6d"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='hyperparameters_selection_explanations', value=hyperparameters_selection_explanations)

# %% [markdown] cell_id="29c2fdc6562d4fbeb6e53e9adb091222" deepnote_block_group="80b87265984e470dbea1d225c5e776d2" deepnote_cell_type="markdown" deepnote_sorting_key="35" deepnote_source="### C.3 Fit Model" id="VDjdjQjFmkLe"
# ### C.3 Fit Model

# %% cell_id="a1a2483668854820981be2b0d4b8d728" deepnote_block_group="cca10c9936ca43a2926ea8b298d13f42" deepnote_cell_type="code" deepnote_sorting_key="36" deepnote_source="# <Student to fill this section and then remove this comment>" id="0Ub3Nrdgmm2N"
results = []

for n_neighbors in n_neighbors_list:
    for weights in weights_list:
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler',  StandardScaler()),
            ('model',   KNeighborsRegressor(n_neighbors=n_neighbors, weights=weights)),
        ])
        pipeline.fit(X_train[features_list], np.asarray(y_train).flatten())
        y_val_pred = pipeline.predict(X_val[features_list])

        y_val_arr = np.asarray(y_val).flatten()
        mae      = mean_absolute_error(y_val_arr, y_val_pred)
        rmse     = root_mean_squared_error(y_val_arr, y_val_pred)
        mean_err = float(np.mean(y_val_pred - y_val_arr))
        within20 = float(np.mean(np.abs(y_val_pred - y_val_arr) / np.abs(y_val_arr) <= 0.20))
        no_over  = float(np.mean(y_val_arr >= y_val_pred * 0.8))

        results.append({
            'n_neighbors': n_neighbors, 'weights': weights,
            'pipeline': pipeline,
            'MAE': mae, 'RMSE': rmse, 'Mean Error': mean_err,
            'Within 20%': within20, 'No Overestimation': no_over,
        })
        print(f"k={n_neighbors:2d}  weights={weights:8s}  "
              f"MAE={mae:,.0f}  RMSE={rmse:,.0f}  "
              f"Within20%={within20*100:.1f}%  NoOverest={no_over*100:.1f}%")

# %% [markdown] cell_id="753fde5958764d988c9c469500609c5b" deepnote_block_group="540ab4db20644acf84a414d6a7f29362" deepnote_cell_type="markdown" deepnote_sorting_key="37" deepnote_source="---\n## D. Model Evaluation" id="g6Q4izZ7-CFk"
# ---
# ## D. Model Evaluation

# %% [markdown] cell_id="4b8ab19100d4405e8cc959ccc3ebb208" deepnote_block_group="af2a8b88c1a2458e90bed364e8168dd2" deepnote_cell_type="markdown" deepnote_sorting_key="38" deepnote_source="### D.1 Model Technical Performance" id="q43YtqpdeniY"
# ### D.1 Model Technical Performance

# %% cell_id="6ef943cb5119410894bda9c24d73ec5b" deepnote_block_group="1e573851a32a424dacd0658524fc8e5e" deepnote_cell_type="code" deepnote_sorting_key="39" deepnote_source="# <Student to fill this section and then remove this comment>" id="x1Q3oxoNhez5"
# Summary table sorted by Within 20% (business metric)
results_df = pd.DataFrame([{
    'n_neighbors': r['n_neighbors'], 'weights': r['weights'],
    'MAE': round(r['MAE'], 0), 'RMSE': round(r['RMSE'], 0),
    'Mean Error': round(r['Mean Error'], 0),
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'No Overestimation (%)': round(r['No Overestimation'] * 100, 1),
} for r in results]).sort_values('Within 20% (%)', ascending=False)
print(results_df.to_string(index=False))

# Line chart: Within 20% vs n_neighbors for each weight strategy
chart_data = pd.DataFrame([{
    'n_neighbors': r['n_neighbors'],
    'weights': r['weights'],
    'Within 20% (%)': round(r['Within 20%'] * 100, 1),
    'RMSE': round(r['RMSE'], 0),
} for r in results])

line_chart = alt.Chart(chart_data).mark_line(point=True).encode(
    x=alt.X('n_neighbors:O', title='n_neighbors'),
    y=alt.Y('Within 20% (%):Q', title='Within 20% (%)', scale=alt.Scale(zero=False)),
    color=alt.Color('weights:N', title='weights'),
    tooltip=['n_neighbors', 'weights', 'Within 20% (%)', 'RMSE'],
).properties(
    title='KNN: Within 20% by n_neighbors and weights (validation)',
    width=400, height=300,
)
line_chart

# %% cell_id="2fa11cbd101a46758ed3ba1d83719215" deepnote_block_group="cb1be572d3c040d3915c7e5f541db0f8" deepnote_cell_type="code" deepnote_sorting_key="40" deepnote_source="" id="--1-515GOJEG"

# %% cell_id="59f14c053437439abbecf04cccc3c0c5" deepnote_block_group="c3df587fbce3454aa14dbf512b3b65ac" deepnote_cell_type="code" deepnote_sorting_key="41" deepnote_source="# <Student to fill this section and then remove this comment>\nmodel_performance_explanations = \"\"\"\nProvide some explanations on model performance\n\"\"\"" id="4OfznSDMN4cY"
model_performance_explanations = """
Results (validation set, 10 combinations):

  k= 3  distance:  MAE=11,879  RMSE=25,014  MeanErr=-9,428   Within20%=52.5%  NoOverest=96.3%
  k= 3  uniform:   MAE=12,027  RMSE=25,306  MeanErr=-9,608   Within20%=50.6%  NoOverest=96.3%
  k= 5  distance:  MAE=12,085  RMSE=25,234  MeanErr=-9,891   Within20%=50.2%  NoOverest=96.3%
  k= 5  uniform:   MAE=12,255  RMSE=25,517  MeanErr=-10,091  Within20%=49.3%  NoOverest=96.4%
  k=10  distance:  MAE=12,378  RMSE=25,331  MeanErr=-10,667  Within20%=46.8%  NoOverest=97.0%
  k=10  uniform:   MAE=12,604  RMSE=25,572  MeanErr=-10,901  Within20%=45.8%  NoOverest=97.0%
  k=20  distance:  MAE=12,885  RMSE=26,286  MeanErr=-11,213  Within20%=42.0%  NoOverest=96.8%
  k=20  uniform:   MAE=13,154  RMSE=26,615  MeanErr=-11,432  Within20%=40.6%  NoOverest=96.7%
  k=50  distance:  MAE=13,955  RMSE=27,616  MeanErr=-12,331  Within20%=34.7%  NoOverest=96.5%
  k=50  uniform:   MAE=14,303  RMSE=27,960  MeanErr=-12,498  Within20%=32.2%  NoOverest=96.0%

Two clear patterns. First, performance degrades monotonically as k increases. The single
nearest neighbour contains more useful information than averaging across a wider neighbourhood,
which is the opposite of what usually helps for noisy data. This suggests the feature space
is actually quite discriminative -- two cars with the same brand, model year and body type
are genuinely similar in price.

Second, distance weighting consistently beats uniform at every k, though the gap is small
(around 1-2 pp Within 20%). This is expected: the closest neighbour should matter more.

The No Overestimation rate is striking -- it is ~96-97% across all settings. KNN almost
never overestimates. The flip side is a large systematic underestimation (mean error around
-9,000 to -12,500 depending on k). KNN is essentially bounded by training prices and cannot
predict anything above the training price ceiling.
"""

# %% cell_id="b664be3dcd734e299d096e6f511302cf" deepnote_block_group="9dcb7cf276214e408ab249e0942f8807" deepnote_cell_type="code" deepnote_sorting_key="42" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='model_performance_explanations', value=model_performance_explanations)" id="-3F53tNBN4kZ"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='model_performance_explanations', value=model_performance_explanations)

# %% [markdown] cell_id="d3a0f5a6717e4fc3995b798acaebea37" deepnote_block_group="1b2b26b2c1574ae8beca4b024d74e6c4" deepnote_cell_type="markdown" deepnote_sorting_key="43" deepnote_source="### D.2 Business Impact from Current Model Performance\n" id="W1HgZMPcmtu7"
# ### D.2 Business Impact from Current Model Performance
#

# %% cell_id="7261264c530c49eba8055a05322cb037" deepnote_block_group="aae372e54496445caf54771d0e2d89a4" deepnote_cell_type="code" deepnote_sorting_key="44" deepnote_source="# <Student to fill this section and then remove this comment>" id="XGq2RWyqmuKM"
# Best model by Within 20% (business metric)
best = max(results, key=lambda r: r['Within 20%'])
best_pipeline = best['pipeline']
y_val_pred_best = best_pipeline.predict(X_val[features_list])
y_val_arr = np.asarray(y_val).flatten()

print(f"Best (Within 20%): k={best['n_neighbors']}, weights={best['weights']}")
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
    title=f'Best KNN (k={best["n_neighbors"]}, weights={best["weights"]}) — business outcome (validation, n={len(scatter_df)})',
    width=600, height=525,
)

line_data = pd.DataFrame({'x': [scatter_df['Actual Price ($)'].min(),
                                 scatter_df['Actual Price ($)'].max()]})
line_data['y'] = line_data['x']
ref_line = alt.Chart(line_data).mark_line(color='black', strokeDash=[4, 4]).encode(
    x='x:Q', y='y:Q')
(scatter + ref_line)

# %% cell_id="3c9d54ae56b34a26b028a80009cb551f" deepnote_block_group="ca072670c4d24cd2bdad59d56e28dde0" deepnote_cell_type="code" deepnote_sorting_key="45" deepnote_source="" id="ldBmw_YVOJsf"

# %% cell_id="f0ab720e8b144c00b2798e0686df2c54" deepnote_block_group="18da49855cfb4140a169761e0d1c4055" deepnote_cell_type="code" deepnote_sorting_key="46" deepnote_source="# <Student to fill this section and then remove this comment>\nbusiness_impacts_explanations = \"\"\"\nInterpret the results of the experiments related to the business objective set earlier. Estimate the impacts of the incorrect results for the business (some results may have more impact compared to others)\n\"\"\"" id="T532tsbKN7ln"
business_impacts_explanations = """
Best model (k=3, distance): Within 20% = 52.5%, No Overestimation = 96.3%, RMSE = 25,014

Compared to prior models:
  Baseline (DummyRegressor): Within20%=36.5%,  NoOverest=95.7%
  OLS Exp.1 (drop_rows):     Within20%=31.2%,  NoOverest=68.0%
  Ridge Exp.2 (alpha=1):     Within20%=57.4%,  NoOverest=84.9%
  KNN Exp.3 (k=3, distance): Within20%=52.5%,  NoOverest=96.3%  <- this experiment

KNN is the safest model we have built so far -- a 96.3% No Overestimation rate means we
almost never overestimate a car's resale value, which is the failure mode that most directly
hurts RentACar's balance sheet. For a rental company trying to avoid writing down assets, that
is valuable.

However, the Within 20% rate of 52.5% is worse than Ridge, meaning fewer overall valuations
are accurate enough to be useful. The massive negative mean error (-9,428) means we would on
average price cars roughly $9k below market, leaving significant money on the table.

The trade-off in practice: KNN gives conservative, safe estimates but would consistently
undervalue the fleet. Ridge gives more accurate estimates on average but occasionally
overestimates, which is riskier from an accounting perspective.
"""

# %% cell_id="657755b9e6d64f7387e819e645596718" deepnote_block_group="1b91d063647a47488b9c3060087c41ee" deepnote_cell_type="code" deepnote_sorting_key="47" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h3\", key='business_impacts_explanations', value=business_impacts_explanations)" id="Ad-r_nx-N7oy"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h3", key='business_impacts_explanations', value=business_impacts_explanations)

# %% [markdown] cell_id="6dd45407d4484469b2932bff1b46b815" deepnote_block_group="f3b616ee9dfb4bc3aa2902bf2fc56acd" deepnote_cell_type="markdown" deepnote_sorting_key="48" deepnote_source="## E. Conclusion" id="mp1Ie9o8nDl1"
# ## E. Conclusion

# %% cell_id="3aa6b7938d144c109cab02acea60697e" deepnote_block_group="4f8b9f5ad72649ce8b7e36bc4cdc5658" deepnote_cell_type="code" deepnote_sorting_key="49" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_outcome = \"\" # Either 'Hypothesis Confirmed', 'Hypothesis Partially Confirmed' or 'Hypothesis Rejected'" id="fcRVgWd6N_TY"
# <Student to fill this section and then remove this comment>
experiment_outcome = "Hypothesis Confirmed"

# %% cell_id="b24e9ec74ecf4c06b63af866db982990" deepnote_block_group="50df5f4316dd4446be7c2504fe81cf1c" deepnote_cell_type="code" deepnote_sorting_key="50" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_outcomes_explanations', value=experiment_outcome)" id="4eiYtkt0N_V8"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_outcomes_explanations', value=experiment_outcome)

# %% cell_id="738e0304872c48e08be240780d3ddb31" deepnote_block_group="4ad7e4367c1d48f0a38759158734bce1" deepnote_cell_type="code" deepnote_sorting_key="51" deepnote_source="# <Student to fill this section and then remove this comment>\nexperiment_results_explanations = \"\"\"\nReflect on the outcome of the experiment and list the new insights you gained from it. Provide rationale for pursuing more experimentation with the current approach or call out if you think it is a dead end.\nGiven the results achieved and the overall objective of the project, list the potential next steps and experiments. For each of them assess the expected uplift or gains and rank them accordingly. If the experiment achieved the required outcome for the business, recommend the steps to deploy this solution into production.\n\"\"\"" id="6RG2fnxTN_YI"
experiment_results_explanations = """
The hypothesis was confirmed: KNN did not beat ElasticNet Ridge on the business metric.

The key insight is the monotonic decay -- Within 20% drops steadily from 52.5% at k=3 all
the way to 32.2% at k=50. This tells us that a car's single nearest neighbour is more
useful than a broad neighbourhood average, which makes sense given the feature space includes
brand and model one-hot columns. Two cars of the same make, model year and body type are
genuinely similar. But as k grows, we pull in increasingly dissimilar cars and their prices
dilute the prediction.

The No Overestimation rate of ~96% is the clearest sign of the extrapolation problem. KNN
predictions are anchored to training prices. When the validation set contains newer, more
expensive vehicles than anything in training, KNN has no way to predict above the training
ceiling -- it just returns a weighted average of the nearest (still cheaper) training cars.
A Ridge model at least extrapolates via its coefficients.

Whether to prefer Ridge or KNN depends on the business priority. Ridge is more accurate
overall (57.4% Within 20%) but sometimes overestimates. KNN is safer (96% no overestimation)
but consistently underprices, especially for high-value vehicles.

For future experiments, tree-based methods (e.g. Random Forest or Gradient Boosting) are
the most promising next step. They handle high-dimensional mixed feature spaces better than
KNN, can capture non-linear interactions between age/brand/model without the extrapolation
ceiling, and are generally more robust to the kind of distribution shift we see here.
"""

# %% cell_id="6fc8b638285d44e7b4ea498e8cd5c44b" deepnote_block_group="365d0b0d2fe048bf97d56b63410b1982" deepnote_cell_type="code" deepnote_sorting_key="52" deepnote_source="# DO NOT MODIFY THE CODE IN THIS CELL\nprint_tile(size=\"h2\", key='experiment_results_explanations', value=experiment_results_explanations)" id="qbXjp06qN_an"
# DO NOT MODIFY THE CODE IN THIS CELL
print_tile(size="h2", key='experiment_results_explanations', value=experiment_results_explanations)

# %% [markdown] created_in_deepnote_cell=true deepnote_cell_type="markdown"
# <a style='text-decoration:none;line-height:16px;display:flex;color:#5B5B62;padding:10px;justify-content:end;' href='https://deepnote.com?utm_source=created-in-deepnote-cell&projectId=fbbefce8-41ae-47c6-bc64-96decd566c0b' target="_blank">
# <img alt='Created in deepnote.com' style='display:inline;max-height:16px;margin:0px;margin-right:7.5px;' src='data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iODBweCIgaGVpZ2h0PSI4MHB4IiB2aWV3Qm94PSIwIDAgODAgODAiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayI+CiAgICA8IS0tIEdlbmVyYXRvcjogU2tldGNoIDU0LjEgKDc2NDkwKSAtIGh0dHBzOi8vc2tldGNoYXBwLmNvbSAtLT4KICAgIDx0aXRsZT5Hcm91cCAzPC90aXRsZT4KICAgIDxkZXNjPkNyZWF0ZWQgd2l0aCBTa2V0Y2guPC9kZXNjPgogICAgPGcgaWQ9IkxhbmRpbmciIHN0cm9rZT0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIxIiBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPgogICAgICAgIDxnIGlkPSJBcnRib2FyZCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTEyMzUuMDAwMDAwLCAtNzkuMDAwMDAwKSI+CiAgICAgICAgICAgIDxnIGlkPSJHcm91cC0zIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjM1LjAwMDAwMCwgNzkuMDAwMDAwKSI+CiAgICAgICAgICAgICAgICA8cG9seWdvbiBpZD0iUGF0aC0yMCIgZmlsbD0iIzAyNjVCNCIgcG9pbnRzPSIyLjM3NjIzNzYyIDgwIDM4LjA0NzY2NjcgODAgNTcuODIxNzgyMiA3My44MDU3NTkyIDU3LjgyMTc4MjIgMzIuNzU5MjczOSAzOS4xNDAyMjc4IDMxLjY4MzE2ODMiPjwvcG9seWdvbj4KICAgICAgICAgICAgICAgIDxwYXRoIGQ9Ik0zNS4wMDc3MTgsODAgQzQyLjkwNjIwMDcsNzYuNDU0OTM1OCA0Ny41NjQ5MTY3LDcxLjU0MjI2NzEgNDguOTgzODY2LDY1LjI2MTk5MzkgQzUxLjExMjI4OTksNTUuODQxNTg0MiA0MS42NzcxNzk1LDQ5LjIxMjIyODQgMjUuNjIzOTg0Niw0OS4yMTIyMjg0IEMyNS40ODQ5Mjg5LDQ5LjEyNjg0NDggMjkuODI2MTI5Niw0My4yODM4MjQ4IDM4LjY0NzU4NjksMzEuNjgzMTY4MyBMNzIuODcxMjg3MSwzMi41NTQ0MjUgTDY1LjI4MDk3Myw2Ny42NzYzNDIxIEw1MS4xMTIyODk5LDc3LjM3NjE0NCBMMzUuMDA3NzE4LDgwIFoiIGlkPSJQYXRoLTIyIiBmaWxsPSIjMDAyODY4Ij48L3BhdGg+CiAgICAgICAgICAgICAgICA8cGF0aCBkPSJNMCwzNy43MzA0NDA1IEwyNy4xMTQ1MzcsMC4yNTcxMTE0MzYgQzYyLjM3MTUxMjMsLTEuOTkwNzE3MDEgODAsMTAuNTAwMzkyNyA4MCwzNy43MzA0NDA1IEM4MCw2NC45NjA0ODgyIDY0Ljc3NjUwMzgsNzkuMDUwMzQxNCAzNC4zMjk1MTEzLDgwIEM0Ny4wNTUzNDg5LDc3LjU2NzA4MDggNTMuNDE4MjY3Nyw3MC4zMTM2MTAzIDUzLjQxODI2NzcsNTguMjM5NTg4NSBDNTMuNDE4MjY3Nyw0MC4xMjg1NTU3IDM2LjMwMzk1NDQsMzcuNzMwNDQwNSAyNS4yMjc0MTcsMzcuNzMwNDQwNSBDMTcuODQzMDU4NiwzNy43MzA0NDA1IDkuNDMzOTE5NjYsMzcuNzMwNDQwNSAwLDM3LjczMDQ0MDUgWiIgaWQ9IlBhdGgtMTkiIGZpbGw9IiMzNzkzRUYiPjwvcGF0aD4KICAgICAgICAgICAgPC9nPgogICAgICAgIDwvZz4KICAgIDwvZz4KPC9zdmc+' />
# Created in <span style='font-weight:600;margin-left:4px;'>Deepnote</span></a>

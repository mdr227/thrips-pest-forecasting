import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error

df_unfiltered = pd.read_csv("data/data_merged_tidy.csv", parse_dates=['set_date', 'col_date'])

print(df_unfiltered.dtypes)


# check data distribution and fix zero inflation
# xxx


# all features
all_features = [
    'state',
    'site_abbr',
    'set_date',
    'col_date',
    'thrips_count',
    'card_direction',
    'prev_week_count',
    'month',
    'Insecticide_3km',
    'class',
    'cdl_0',
    'radius',
    'Area_m2',
    'Barren',
    'Corn',
    'Cotton',
    'Developed',
    'FallowIdleCropland',
    'Forest',
    'Grain',
    'NoData',
    'Oilseeds',
    'Orchard',
    'PastureHay',
    'Soybeans',
    'VegetablesSmallFruit',
    'WaterWetlands',
    'pr',
    'tmax',
    'tmin'
]


# select features
features = [
    'state',
    'site_abbr',
    'set_date',
    'col_date',
    'card_direction',
    'prev_week_count',
    'month',
    'Insecticide_3km',
    'class',
    'cdl_0',
    'radius',
    'Area_m2',
    'Barren',
    'Corn',
    'Cotton',
    'Developed',
    'FallowIdleCropland',
    'Forest',
    'Grain',
    'NoData',
    'Oilseeds',
    'Orchard',
    'PastureHay',
    'Soybeans',
    'VegetablesSmallFruit',
    'WaterWetlands',
    'pr',
    'tmax',
    'tmin'
]

# target feature
target_feature = ['thrips_count']

# dummy model fitting
# xxx

## use random forest plus long short-term memory to account for weather and pest time patterns
# potentially integrate hurdle model to deal with zero inflation?

# template for random forest
MODEL = RandomForestRegressor(n_estimators=TREES, random_state=SEED)
MODEL.fit(TRAIN[FEATURES], TRAIN['TARGET_COL'])
PRED = MODEL.predict(NEW[FEATURES])


# tuning
# Grid selection
train, test = train_test_split(df, test_size=0.2, random_state=42)    # the folds come from train
print(len(train), 'rows in train; each of 5 folds holds', len(train) // 5)

search = GridSearchCV(DecisionTreeRegressor(random_state=42),
                      param_grid={'max_depth': [2, 3, 4, 6, 8, None]},
                      cv=5, scoring='neg_mean_absolute_error')
search.fit(train[features], train[target_feature])
print(pd.DataFrame(search.cv_results_)[['params', 'mean_test_score', 'std_test_score']].round(0))
test_pred = search.predict(test[features])            # the best depth, refitted on all of train
test_mae = mean_absolute_error(test[target_feature], test_pred)
print(search.best_params_, f'test MAE {test_mae:.0f}')










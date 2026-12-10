import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, mean_absolute_percentage_error
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor




## decision tree regressor
# load data csv
df = pd.read_csv("week11/used_cars.csv")

# look st data types
print(df.dtypes)

# random split on data
#train_df, test_df = train_test_split(
    # df,
    # test_size=0.25,
    # random_state=42)

time_mask = df['year']<=2022
train_df = df[time_mask]

# pull not later than 2022 years
test_df = df[~time_mask]

# look at datasets
print(train_df)
print(test_df)

# prefitting prep
feature_columns = ['brand', 'year', 'miles', 'condition']
train_df_X = train_df[feature_columns]
feature_output = ['price_usd']
train_df_Y = train_df[feature_output]
#train_df_Y = train_df['price_usd']

# same for test
test_df_X = test_df[feature_columns]
test_df_Y = test_df[feature_output]

# fit training
dummy = RandomForestRegressor()
dummy.fit(train_df_X, train_df_Y)

# first, get predicted values
pred_y = dummy.predict(test_df_X)
# test_df_y hold ground truths
# then, extract metics
RMSE = np. sqrt(mean_squared_error(test_df_Y, pred_y))
MAE = mean_absolute_error(test_df_Y, pred_y)
R2 = r2_score(test_df_Y, pred_y)

print(RMSE)
print(MAE)
print(R2)




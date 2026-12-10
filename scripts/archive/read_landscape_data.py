import pandas as pd
import matplotlib.pyplot as plt

# Load data files (from 2024)
df_cld = pd.read_csv("data/cdlsummary.csv")
df_weather = pd.read_csv("data/weather.csv")
df_insecticide = pd.read_csv("data/insecticidesummary.csv")

select_radius_scale = ['3km']
df_insecticide = df_insecticide
df_cld = df_cld[df_cld['radius'].isin(select_radius_scale)]

# grower data from 2026
df_grower = pd.read_csv("data/grower_data.csv")

print(df_cld.columns)
print(df_weather.columns)
print(df_insecticide.columns)

# merge climate, insecticide, and weather data with cleaned grower data
df_merge_all = (
    df_grower
    .merge(df_insecticide, on=['state', 'site_abbr'], how='left', validate='many_to_one')
    .merge(df_cld, on=['state', 'site_abbr'], how='left', validate='many_to_one')
    .merge(df_weather, on=['state', 'site_abbr', 'month'], how='left', validate='many_to_one')
)

# clean up data for only relevant columns
select_columns = ['state', 'site_abbr', 'set_date', 'col_date', 'month',
                  'thrips_count', 'card_direction', 'prev_week_count',
                  'Insecticide_3km',
                  'class', 'cdl_0', 'radius', 'Area_m2', 'Barren', 'Corn', 'Cotton',
                  'Developed', 'FallowIdleCropland', 'Forest', 'Grain', 'NoData',
                  'Oilseeds', 'Orchard', 'PastureHay', 'Soybeans', 'VegetablesSmallFruit', 'WaterWetlands',
                  'pr', 'tmax', 'tmin'
                  ]

df_merge_all_tidy = df_merge_all[select_columns]

print(df_merge_all_tidy.columns)

print(df_merge_all_tidy)

df_merge_all_tidy.to_csv('data/data_merged_tidy.csv', index=False)

import pandas as pd
import matplotlib.pyplot as plt

# Load data file
df = pd.read_excel("C:/Users/mykal/OneDrive/Documents/ansc597/project/data/StickyCardCounts_2026_NJ.xlsx")
#print(df.columns)

# strip spaces from column names
df.columns = df.columns.str.strip()

# remove undesired columns
df = df.drop(columns=['Orius', 'Notes', 'Initials', 'Counted_Date', 'Unnamed: 11', 'Unnamed: 12', 'Key'])
print(df.columns)

# make grower column from end of location column
df['site_abbr'] = df['Location'].str.split(r'[-_]').str[1]
# make card direction
df['card_direction'] = df['CardID'].str.split(r'[-_]').str[0]
print(df)

print(df['CardID'].unique())

# subset desired columns
df_subset = df.drop(columns=['Location', 'Position'])

# inspect data qualities and types
print(df.dtypes)    # types are appropriate for data
# print(df.head())

# # check for duplicated rows
print(df.duplicated().sum())    # no duplicates

# rename column names
df_subset = df_subset.rename(columns={'SetDate': 'set_date', 'CollectionDate': 'col_date','CardID' : 'card_id', 'Thrips' : 'thrips_count'})

print(df_subset)


# hist plot of thrips_count
# df_subset['thrips_count'].hist(bins=50)
# plt.show()

# df_subset.plot(x='col_date', y='thrips_count')
# plt.show()

# audit the file
print(df_subset.dtypes)
print(df_subset.isna().sum())
print(df_subset.duplicated().sum())
print(df_subset.describe())
print(df_subset['thrips_count'].value_counts())

# print row with nan value in thrips count
# Print rows where column 'A' has a NaN value
print(df_subset[df_subset['thrips_count'].isna()])
# drop row with nan value
df_subset.dropna(inplace=True)
# check to make sure row was dropped
print(df_subset.iloc[34:37])

# calculate stats features
# df_agg = df_subset.groupby(['state', 'site_abbr', 'set_date', 'col_date'])['thrips_count'].agg(['mean', 'std', 'count']).reset_index()
# print(df_agg.head(10))

# print(df_agg['site_abbr'].unique())

# # full summary
# df_agg_summary = df_subset.groupby(['state', 'site_abbr'])['thrips_count'].agg(['mean', 'std', 'count']).reset_index()
# print(df_agg_summary)
# # growers BH and GP have low sample counts, so should be pulled

# df_agg['mean'].hist(bins=50)
# plt.show()

# selected growers included only
select_growers = ['BM', 'BS', 'MS', 'SS']

df_filtered = df_subset[df_subset['site_abbr'].isin(select_growers)]

print(df_filtered['site_abbr'].unique())
print(df_filtered['card_direction'].unique())

print(df_filtered)

# df_filtered['mean'].hist(bins=50)
# plt.show()

# sort by grower and date in order
print(df_filtered.sort_values(by=['site_abbr', 'set_date']))

# make month column
df_filtered['month'] = df_filtered['col_date'].dt.strftime('%m')

print(df_filtered)

# make previous week count feature
# # Create a lookup table shifting each date forward by 7 days
# prev_week_df = df_filtered[['state', 'site_abbr', 'card_direction', 'col_date',  'thrips_count']].copy()
# prev_week_df['col_date'] = prev_week_df['col_date'] + pd.Timedelta(days=7)



# 1. Ensure col_date is datetime and sort chronologically
df = df_filtered.sort_values(['state', 'site_abbr', 'card_direction', 'col_date']).copy()

# 2. Grab the previous collection's count per group and fill the first week with 0
df['prev_week_count'] = (
    df.groupby(['state', 'site_abbr', 'card_direction'])['thrips_count']
    .shift(1)
    .fillna(0)
)

print(df)

# sort by col_date
df = df.sort_values(by='col_date')
print(df)

# save tidied data and write to csv
df.to_csv('data/grower_data.csv', index=False)

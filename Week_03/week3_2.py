import ssl
# Bypass SSL verification checks globally
ssl._create_default_https_context = ssl._create_unverified_context
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")
print(df.head())

# Task 1 - Dataset Understanding

# 1. Print the shape of the dataset
print(df.shape)

# 2. Print the column names
print(df.columns)

# 3. Print the first 5 rows
print(df.head())

# 4. Identify the target variable
# The target variable is 'survived' because we want to
# understand whether a passenger survived or not.
# 1 represents survived and 0 represents did not survive.

print(df.isna())

# 1. Check missing values per column
print(df.isna().sum())

# 2. Identify columns containing missing values
# age: 177
# embarked: 2
# deck: 688
# embark_town: 2

# 3. Fill missing ages with the median
df['age'] = df['age'].fillna(df['age'].median())

# Check missing values after filling
print(df.isna().sum())

# Task 3 - Survival Rates by Category

# 1. Survival rate by sex
print(df.groupby('sex')['survived'].mean())

# 2. Survival rate by class
print(df.groupby('class')['survived'].mean())

# 3. Survival rate by embark_town
print(df.groupby('embark_town')['survived'].mean())

# Observations
# 1. Female passengers had a higher survival rate
# of 74.20% compared to 18.89% for males.

# 2. First-class passengers had the highest survival
# rate of 62.96%, followed by second-class passengers
# at 47.28% and third-class passengers at 24.24%.

# 3. Passengers who boarded at Cherbourg had the
# highest survival rate of 55.36%, followed by
# Queenstown at 38.96% and Southampton at 33.70%.

# Task 4 - Filtering & Queries

# 1. How many passengers were female AND in first class?
first_class_females = df[(df['sex'] == 'female') & (df['class'] == 'First')]
print(len(first_class_females))

# 2. What is the survival rate of children (age < 16)?
children = df[df['age'] < 16]
print(children['survived'].mean())

# 3. What is the survival rate of males in third class?
third_class_males = df[(df['sex'] == 'male') & (df['class'] == 'Third')]
print(third_class_males['survived'].mean())

# Task 5 - Derived Column: Child vs Adult

# Create a new column called age_group
df['age_group'] = 'adult'
df.loc[df['age'] < 16, 'age_group'] = 'child'

# Compute survival rate by age_group
print(df.groupby('age_group')['survived'].mean())

# Task 6 - Advanced Group Insight

# Group passengers by class and sex
summary = df.groupby(['class', 'sex'], observed=True).agg(
    passenger_count=('survived', 'size'),
    survival_rate=('survived', 'mean')
)

# Sort survival rate in descending order
summary = summary.sort_values('survival_rate', ascending=False)

print(summary)

# Task 7 - Final Reporting Output

# Create the final DataFrame
final_df = summary.reset_index()

# Arrange columns in the required order
final_df = final_df[['sex', 'class', 'passenger_count',
                     'survival_rate']]

# Display the final report
print(final_df.to_string(
    index=False,
    formatters={'survival_rate': '{:.2%}'.format}
))



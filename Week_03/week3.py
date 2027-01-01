print("Hello World")


import ssl
# Bypass SSL verification checks globally
ssl._create_default_https_context = ssl._create_unverified_context
import pandas as pd
import seaborn as sns

df = sns.load_dataset("tips")
print(df.head())

# Task 1 – First Look at the Dataset
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())

print(df.isna())

# Answers to Diagnostic Questions
# 1. The dataset contains 244 rows and 7 columns.
# 2. The numeric columns are total_bill, tip and size.
# 3. The categorical columns are sex, smoker, day and time.

# Task 2 – Selection & Indexing
print(df[['total_bill', 'tip', 'day', 'time']].head())
print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ['total_bill', 'tip']])

# Mini-task:
# Select the last 5 rows
print(df.iloc[-5:])
# Select rows 20 to 30 and columns total_bill and size
print(df.loc[20:30, ['total_bill', 'size']])

# Task 4 – Filtering & Querying
print(df[df['day'] == 'Sun'])
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])

# Using query:
print(df.query("day == 'Sun' and total_bill > 20"))

# Part 5 - Summary & Group Insights
print(df.describe())
print(df.groupby('day')['tip'].mean())
print(df.groupby('sex')[['total_bill', 'tip']].mean())

# Mini-Challenge

# 1. Which day has the highest average tip?
print(df.groupby('day')['tip'].mean().idxmax())

# 2. Which time has the highest average total bill?
print(df.groupby('time')['total_bill'].mean().idxmax())

# Reflection and Discussion

# Question 1: What is the difference between selection and filtering?
# Answer:
# Selection involves choosing specific rows or columns by their
# positions or labels, while filtering returns rows that meet
# specified conditions.

# Question 2: Why might query() be useful?
# Answer:
# query() makes it easier to filter data using readable
# expressions, especially when combining multiple conditions.

# Question 3: What is one insight you discovered from groupby()?
# Answer:
# Sunday recorded the highest average tip of 3.26,
# while Friday recorded the lowest average tip of 2.73.

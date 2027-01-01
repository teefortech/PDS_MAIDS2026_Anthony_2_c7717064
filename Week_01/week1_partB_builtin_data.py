# Task 1: Setup
import pandas as pd
import seaborn as sns

# Task 2: Loading Built-in Datasets
iris = sns.load_dataset('iris')
print(iris.head())

# Answers to the Diagnostic Questions
# 1. Each row represents an individual iris flower.
# 2. Each column represents a characteristic of the flower,
# such as sepal length, petal width or species.
# 3. The dataset contains 150 rows and 5 columns.

# Task 3: Understanding Dataset Structure
print(iris.shape)
print(iris.columns)
print(iris.dtypes)
iris.info()

# The dataset contains four numerical columns representing
# sepal and petal measurements and one categorical column
# representing the flower species. There are no missing values.

# Task 4: Data Selection and Indexing
# Select the first row
print(iris.iloc[0])

# Select rows 10 to 20
print(iris.iloc[10:20])

# Select two specific columns
print(iris[['sepal_length', 'petal_length']])

# Task 5: Conditional Filtering

# 1. Records where species is setosa
setosa = iris[iris['species'] == 'setosa']
print('Setosa:', len(setosa))

# 2. Records where sepal length is greater than 5
long_sepals = iris[iris['sepal_length'] > 5]
print('Sepal length above 5:', len(long_sepals))

# 3. Combine both conditions using AND (&)
both = iris[(iris['species'] == 'setosa') & (iris['sepal_length'] > 5)]
print('Both conditions:', len(both))

# Task 6: Missing Data Awareness
print(iris.isna().sum())

# If no missing values exist, discuss why missing data is still important in real-world datasets.

# Ans:
# Missing values are absent in the Iris dataset.

# However, in real world datasets missing measurements may cause bias in results.
# For example, if petal lengths are longer, they may be less likely to be measured,
# causing average petal length to appear smaller than it actually is.

# Reflection & Diagnostic Check

# Qusn 1:  Why is it important to understand data before modelling?
#Ans:
# Understanding the data allows for easier recognition of errors and easier
# identification of relevant variables to use in the model.
# To predict the species of iris flower I would use petal and sepal length and
# width as inputs and the species of iris as the output.

# Qusn 2: What is the difference between selecting rows and filtering rows?
# Ans:
# Selecting rows returns records that have specific row labels or index numbers.
# Filtering rows returns records that meet a specified condition, for example species of iris equal to setosa.

# Qusn 3: What questions would you ask about a dataset before analysis?
# Ans:
# How was the data collected?
# Are there any missing values or duplicates?
# Are measurements of different variables recorded in the same units?
# Is there an equal representation of the various iris species in the dataset?

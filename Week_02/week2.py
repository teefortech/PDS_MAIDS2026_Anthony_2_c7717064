# print("numpy example test")
import numpy as np

# Basic arrays
a = np.array([2, 3, 4])
print(a)
print(a.dtype)
b = np.array([1.2, 3.5, 5.1])
print(b.dtype)

# 2D & explicit types
c = np.array([[1, 2], [3, 4]])
print(c)

# Built - in array generators
zeros = np.zeros((3, 4))
print(zeros)
ones = np.ones((2, 3), dtype=np.int16)
print(ones)
empty = np.empty((2, 3))
print(empty)

# Mini-exercise
# Question: Create 100 points between 0 and 2π and compute sine:
from numpy import pi
x = np.linspace(0, 2 * pi, 100)
y = np.sin(x)

# Vectorised Operations (20 mins)
a = np.array([20, 30, 40, 50])
b = np.arange(4)

# Task 5: Elementwise arithmetic
a - b
b ** 2
10 * np.sin(a)

# Task 6: Matrix multiplication
A = np.array([[1, 1], [0, 1]])
print(A)
B = np.array([[2, 0], [3, 4]])
print(B)
print(A * B) # elementwise
print(A @ B) # matrix product

# Axis-Based Computation
b = np.arange(12).reshape(3, 4)
print(b)

#Task 7: Axis operations
b.sum(axis=0) # column sums
b.min(axis=1) # row minimums
b.cumsum(axis=1)

# Key idea:
# • axis=0 → down columns
# • axis=1 → across rows
# Indexing, Slicing & Masking
a = np.arange(10) ** 3

# Task 8: Slicing
print(a[2])
print(a[2:5])
print(a[:6:2])
print(a[::-1])

# Boolean masking
print(a[a > 100])

# Task 9 : 2D indexing
def f(x, y):
    return 10 * x + y
b = np.fromfunction(f, (5, 4), dtype=int)
print(b[:, 1])
print(b[1:3, :])

# Shape Manipulation & Restructuring
a = np.floor(10 * np.random.random((3, 4)))
# Task 10 : Shape operations
print(a.shape)
print(a.ravel())
print(a.reshape(6, 2))

#Exercise
#Question: Explain:
# • view vs copy
# • reshape with -1

# Task 11: Stacking & splitting
print(np.vstack((a, a)))
print(np.hstack((a, a)))
print(np.hsplit(a, 2))

#Mini Case Study
#Scenario: Sensor data (engineering & DS crossover)
sensor = np.array([
[21.5, 22.1, 21.9],
[20.9, 21.3, 21.0],
[22.4, 22.8, 23.0]
])
#Tasks:
#1. Mean temperature per sensor
#2. Max temperature overall
#3. Normalise readings
#4. Identify readings > mean

#Challenge:
data = np.random.randint(0, 100, size=(10, 5))
#Students must:
#• Find column means
#• Zero-center the data
#• Extract values > 1 standard deviation
#• Explain result in comments

#Reflection and Discussion
#Students answer in comments:
#1. Why is NumPy essential before pandas?



#2. Which operation replaced a loop?



#3. How does NumPy help machine learning?


#PDS_Practical 2.2
y = np.sin(x)
print(y)

a = np.array([20, 30, 40, 50])
print(a)

b = np.arange(4)
print(b)
n = a - b
print(n)
b ** 2
10 * np.sin(a)

## Case Study Dataset
scores = np.array([
[55, 62, 71, 68],
[78, 85, 88, 90],
[45, 50, 48, 52],
[90, 92, 94, 96],
[60, 65, 70, 75]
])

# Case study tasks: Answer in comments.
# Task 1 – Understand the Data
# Shape of the arrar
s = scores
print(s.shape)

# QUS: 1. Print the shape of the array
n = s.itemsize
print(n)

# QUS: 2. How many students are there?
total = sum(s)
print(total)

# QUS: 3. How many assessments are there?


#Task 2 – Average Performance
#1. Calculate the average score per student
#2. Calculate the average score per assessment


#Task 3 – Pass / Fail Analysis
#Assume:
#• Pass mark = 40
#1. Identify which students passed all assessments
#2. Count how many students passed all assessments


#Task 4 – High Performers
#Assume:
#• Distinction = 70 or above
#1. Identify students who achieved a distinction on average
#2. Print their average scores
##


#Task 5 – Normalisation
#Normalise the scores so that all values lie between 0 and 1.
#(Hint: use min–max normalisation)


#Task 6 – Data Filtering
#1. Extract all scores above the overall mean
#2. Count how many such scores exist


#Task 7 – Reflection
#Answer in comments:
#• Why is NumPy more suitable than Python lists here?
#• Which task would be hardest without NumPy?






'''
Case Study 2: Problem Statement Using the car_crashes dataset: 
1. Create a NumPy array of total crashes from the dataset. (2 M) 
2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
3. Check for missing values and fill missing entries in not_distracted using the column mean. 
(5 M) 4. Select all rows where speeding rate is greater than median. (5 M)
5. Plot a scatter plot of alcohol vs speeding. (8 M)

'''
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset('car_crashes')

# Display first 5 rows
df.head()

total_crashes = np.array(df['total'])

print("Total Crashes:")
print(total_crashes)

alcohol_series = pd.Series(df['alcohol'])

print("Alcohol-related crashes:")
print(alcohol_series)

# Check missing values
print("Missing values:")
print(df.isnull().sum())

# Fill missing values with mean
df['not_distracted'] = df['not_distracted'].fillna(
    df['not_distracted'].mean()
)

# Check missing values again
print("\nAfter filling missing values:")
print(df['not_distracted'].isnull().sum())

# Calculate median
median_speeding = df['speeding'].median()

# Select rows greater than median
high_speeding = df[df['speeding'] > median_speeding]

print("Median Speeding:", median_speeding)

print("\nRows where speeding is greater than median:")
print(high_speeding)

plt.figure(figsize=(8, 5))

plt.scatter(df['alcohol'], df['speeding'])

plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Alcohol vs Speeding')

plt.show()
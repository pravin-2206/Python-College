'''
Case Study 1: Problem Statement Using the Tips dataset:
1. Extract total_bill and tip as NumPy arrays. (2 M) 
2. Detect missing values in tip and total_bill. (5 M)
3. Fill missing tip with the median. (5 M) 
4. Rank customers by tip percentage. (5 M)
5. Scatter plot: total bill vs tip. (8 M) 
'''

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips datasets
tips = sns.load_dataset('tips')
print(tips.head())

#2 Detect missing values in tip and total_bill
missing_total_bill = tips["total_bill"].isna()
missing_tip = tips["tip"].isna()

print("Missing total_bill:", missing_total_bill.sum())
print("Missing tip:", missing_tip.sum())

# 3. FILL missing tip with the median. (5 M)

median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)

print("\nMedian tip:", median_tip)
print("Missing tip values after filling:", tips['tip'].isna().sum())

# 4. Rank customers by tip percentage. (5 M)

tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100

tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\nTop 5 ranked customers by tip percentage:")
print(tips[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head())


# 5. Scatter plot: total bill vs tip. (8 M)

plt.figure(figsize=(8, 6))
plt.scatter(tips['total_bill'], tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Scatter Plot: Total Bill vs Tip')
plt.grid(True)
plt.show()
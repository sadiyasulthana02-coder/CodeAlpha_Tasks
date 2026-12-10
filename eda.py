# CodeAlpha - Task 2: Exploratory Data Analysis (EDA)
# Author: Sadiya Sulthana
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Data
df = pd.read_csv('sales_data.csv')
print("Shape:", df.shape)
print(df.isnull().sum())

# 2. Data Cleaning
df = df.dropna()
print("After Cleaning:", df.shape)

# 3. Basic Statistics
print(df.describe())

# 4. Sales by Category & Region
print(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))
print(df.groupby('Region')['Sales'].sum().sort_values(ascending=False))

# 5. Correlation
print(df[['Sales','Quantity','Profit','Discount']].corr())

# 6. Visualizations
plt.hist(df['Sales'], bins=25)
plt.title('Distribution of Sales')
plt.savefig('task2_1_sales_dist.png'); plt.show()

df.boxplot(column='Profit', by='Category')
plt.title('Profit by Category')
plt.savefig('task2_2_profit_box.png'); plt.show()

monthly = df.groupby('Month')['Sales'].mean()
plt.plot(monthly.index, monthly.values, marker='o')
plt.title('Average Sales per Month')
plt.savefig('task2_4_monthly_avg.png'); plt.show()
print("EDA Completed!")

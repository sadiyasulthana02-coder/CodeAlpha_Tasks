# CodeAlpha - Task 3: Data Visualization
# Author: Sadiya Sulthana
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sales_data.csv')

# 1. Monthly Trend - Line Chart
monthly = df.groupby('Month')['Sales'].sum()
plt.plot(monthly.index, monthly.values, marker='o', color='#FF6B6B', linewidth=3)
plt.title('Monthly Sales Trend')
plt.savefig('task3_1_monthly_trend.png'); plt.show()

# 2. Category Sales - Bar Chart
cat = df.groupby('Category')['Sales'].sum().sort_values()
plt.barh(cat.index, cat.values)
plt.title('Total Sales by Category')
plt.savefig('task3_2_category_sales.png'); plt.show()

# 3. Region Share - Pie Chart
reg = df.groupby('Region')['Sales'].sum()
plt.pie(reg.values, labels=reg.index, autopct='%1.1f%%')
plt.title('Sales Share by Region')
plt.savefig('task3_3_region_pie.png'); plt.show()

# 4. Sales vs Profit - Scatter Plot
for cat_name in df['Category'].unique():
    sub = df[df['Category']==cat_name]
    plt.scatter(sub['Sales'], sub['Profit'], label=cat_name, alpha=0.6)
plt.title('Sales vs Profit')
plt.legend()
plt.savefig('task3_4_profit_scatter.png'); plt.show()
print("Task 3 Done!")

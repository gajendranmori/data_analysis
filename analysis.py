import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("retail_store_data.csv")

print(df.head())
df.info()

# Convert date
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# CREATE REQUIRED COLUMNS FIRST
df['SalesAmount'] = df['Quantity'] * df['UnitPrice']
print('====== Sales Amount ======')
print(df['SalesAmount'])

df['TotalCost'] = df['Quantity'] * df['CostPrice']
print('====== Total Cost ======')
print(df['TotalCost'] )

df['Profit'] = df['SalesAmount'] - df['TotalCost']
print("======= Profit =======")
print(df['Profit'])

# NOW this will work
print(df[['SalesAmount','Profit']].describe())

category_sales = df.groupby('Category')['SalesAmount'].sum()	# find category wise sales
print("======= Category Sales  =======")
print(category_sales)

# Visualization
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.show()

# Sales Trend Over Time
date_wise_sales = df.groupby('OrderDate')['SalesAmount'].sum()

print("======= Date Wise Sales =======")
print(date_wise_sales)

date_wise_sales.plot(kind='line')
plt.title("Sales Trend Over Time")
plt.xlabel("Order Date")
plt.ylabel("Sales Amount")
plt.show()


df.to_csv("cleaned_retail_data.csv", index=False)	# export clean data for power BI
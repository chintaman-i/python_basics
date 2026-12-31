# import numpy as np
# # numbers=[10,20,30,40,50]
# # print(numbers)
# #python list to numpy Python
# marks=np.array([30,40,35,50,55])
# # print(marks +5)
# # print(marks *2)
# # print(marks +marks)
# # print(marks.size)
# # print(np.max(marks))
# # print(np.min(marks))
# # print(np.mean(marks))
# # print(np.sum(marks))


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales.csv")

# quantity_array=df['Quantity'].to_numpy()
# price_array=df['Price'].to_numpy()

# print(quantity_array[:5])
# print(price_array[:5])

# print(quantity_array.shape)
# print(price_array.shape)

# print(np.mean(price_array))


# print("First 10 ",df.head(10))

filtered_df = df[df["Price"] > 50]

 # print("Products whose price > 50\n",filterd_df)

# print(filtered_df[["Product", "Category", "Price"]])


# count_catogery=df['Category'].value_counts()

# print("Toltal counts of Category\n",count_catogery)

# print("Count of filterde data set Category\n",filtered_df["Category"].value_counts())

# filtered_df=df[df['Quantity']>=3]

# print(filtered_df)


# ==========================================
# IMPORT LIBRARIES AND LOAD DATASET
# ==========================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales.csv")

print(df.head())
print(df.head(10))
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.describe())


# ==========================================
# 1. NUMPY
# ==========================================

# Convert Pandas columns into NumPy arrays
quantity_array = df["Quantity"].to_numpy()
price_array = df["Price"].to_numpy()

# First five elements
print(quantity_array[:5])
print(price_array[:5])

# Shape
print(quantity_array.shape)
print(price_array.shape)

# Dimensions and size
print(quantity_array.ndim)
print(quantity_array.size)
print(quantity_array.dtype)

# Array operations
a = np.array([10, 20, 30])
b = np.array([2, 4, 6])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)

# Universal array functions
print(np.sqrt(a))
print(np.square(a))
print(np.exp(a))
print(np.log(a))
print(np.abs(a))

# Statistical functions
print(np.sum(price_array))
print(np.mean(price_array))
print(np.median(price_array))
print(np.std(price_array))
print(np.max(price_array))
print(np.min(price_array))

# Sorting and reshaping
print(np.sort(price_array))
print(np.reshape(np.array([1, 2, 3, 4, 5, 6]), (2, 3)))

# Axis operations
data = np.array([[10, 20, 30],
                 [40, 50, 60]])

print(np.mean(data, axis=0))  # Column-wise
print(np.mean(data, axis=1))  # Row-wise


# ==========================================
# 2. PANDAS SERIES AND DATAFRAME
# ==========================================

# Series
s = pd.Series([10, 20, 30, 40])
print(s)
print(s.mean())
print(s.max())
print(s.min())
print(s.sum())

# Series with custom index
s = pd.Series([100, 200, 300],
              index=["A", "B", "C"])
print(s)

# DataFrame
print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.size)
print(df.columns)
print(df.index)
print(df.dtypes)

# Selecting columns
print(df["Product"])
print(df[["Product", "Category", "Price"]])

# Selecting rows
print(df.iloc[0])
print(df.iloc[0:5])

# Selecting using loc
print(df.loc[0])
print(df.loc[0:4, ["Product", "Price"]])

# Filtering
print(df[df["Price"] > 50])
print(df[df["Quantity"] >= 3])
print(df[df["Category"] == "Electronics"])

# Multiple conditions
print(df[(df["Price"] > 50) & (df["Quantity"] >= 2)])
print(df[(df["Price"] > 50) | (df["Quantity"] >= 3)])

# Count categories
print(df["Category"].value_counts())
print(df["Category"].nunique())
print(df["Category"].unique())

# Sorting
print(df.sort_values("Price"))
print(df.sort_values("Price", ascending=False))
print(df.sort_values(["Category", "Price"]))

# Ranking
print(df["Price"].rank())
print(df["Price"].rank(ascending=False))

# Missing data
print(df.isnull())
print(df.isnull().sum())
print(df.notnull())

# Drop missing rows
print(df.dropna())

# Drop missing columns
print(df.dropna(axis=1))

# Fill missing values
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].mean())

# Drop duplicate records
print(df.duplicated())
df = df.drop_duplicates()

# Data alignment
s1 = pd.Series([10, 20, 30], index=["A", "B", "C"])
s2 = pd.Series([40, 50, 60], index=["B", "C", "D"])

print(s1 + s2)

# Concatenation
df1 = df.head(5)
df2 = df.tail(5)
print(pd.concat([df1, df2]))


# ==========================================
# 3. STATISTICAL ANALYSIS
# ==========================================

# Select numerical columns
numerical_data = df.select_dtypes(include=np.number)

# Exclude OrderID because it is an identifier
numerical_data = df[["Quantity", "Price"]]

# Mean, Median and Standard Deviation
mean = np.mean(numerical_data, axis=0)
median = np.median(numerical_data, axis=0)
std = np.std(numerical_data, axis=0)

# Store results in DataFrame
stat = pd.DataFrame({
    "Mean": mean,
    "Median": median,
    "Standard Deviation": std
})

print(stat)


# ==========================================
# 4. GROUPBY ANALYSIS
# ==========================================

# Group by Category
group = df.groupby("Category")

# Average Quantity
print(group["Quantity"].mean())

# Average Price
print(group["Price"].mean())

# Multiple columns average
category_avg = df.groupby("Category")[
    ["Quantity", "Price"]
].mean()

print(category_avg)

# Highest average price
print(category_avg["Price"].idxmax())

# Highest average quantity
print(category_avg["Quantity"].idxmax())

# Group count
print(df.groupby("Category").size())

# Group sum
print(df.groupby("Category")["Quantity"].sum())


# ==========================================
# 5. MATPLOTLIB
# ==========================================

# LINE PLOT
plt.figure(figsize=(8, 5))
plt.plot(df["OrderID"], df["Price"], marker="o")
plt.title("Order Price Line Plot")
plt.xlabel("Order ID")
plt.ylabel("Price")
plt.grid()
plt.show()


# BAR GRAPH
category_avg_price = df.groupby("Category")["Price"].mean()

plt.figure(figsize=(8, 5))
plt.bar(category_avg_price.index,
        category_avg_price.values,
        color=["red", "green", "blue", "orange"])

plt.title("Average Price by Category")
plt.xlabel("Category")
plt.ylabel("Average Price")
plt.show()


# PIE CHART
category_count = df["Category"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(category_count.values,
        labels=category_count.index,
        autopct="%1.1f%%")

plt.title("Products by Category")
plt.show()


# SCATTER PLOT
plt.figure(figsize=(8, 5))
plt.scatter(df["Quantity"], df["Price"])

plt.title("Quantity vs Price")
plt.xlabel("Quantity")
plt.ylabel("Price")
plt.show()


# HISTOGRAM
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=5, edgecolor="black")

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()


# ==========================================
# END
# ==========================================


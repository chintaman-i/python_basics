import numpy as np

marks = [78,85,53,95]
total = 0
for m in marks:
    total = total+m
average = total/len(marks)
print("Average:",average)

marks = np.array([78,85,53,95])
avg = marks.mean()
print("Average:",avg)

marks = np.array([90])
print(marks)

marks = np.array([78,85])
print(marks)

marks=np.array([
    [78,85,94,82],
    [89,45,67,73],
    [74,97,78,88]
])
print(marks)

print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arange(1,11))
print(np.linspace(0,100,5))

print(marks[0])
print(marks[:,0])
print(marks[1,2])
print(marks[0:2,:])

print(marks)
print(marks+5)
print(marks*2)
print(marks-10)
print(marks/5)

print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

print(marks.mean(axis=0))
print(marks.mean(axis=1))

students = np.array([
    "Sneha","Riya","Siya","Piya"
])

marks=np.array([
    [78,85,94,82],
    [19,45,67,73],
    [74,97,78,88],
    [87,67,85,77],
    [98,79,87,78]
])

stud_avg = marks.mean(axis=0)
print(stud_avg)

sub_avg = marks.mean(axis=0)
print(sub_avg)

at_risk = students[stud_avg<75]
print(at_risk)

failed = (marks<40).sum(axis=1)
print(failed)

highest = marks.max(axis=0)
print(highest)

hig=marks.max(axis=1)
print(hig)

top_stud = students[stud_avg>75]
print("Students above 75% are:",top_stud)

low = marks.min(axis=0)
print(low)

failed_count=(marks<40).sum(axis=0)
print(failed_count)

updated_marks=np.clip(marks+5,0,100)

print("Original marks:\n",marks)
print("Updated marks:\n",updated_marks)

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [2,3],
    [4,5]
])

print(A*B)
print(A@B)

print(A.T)

v = np.array([3,4])
print(np.linalg.norm(v))

sales = np.array([
    [100,120,150,130,160],
    [80,95,84,57,69],
    [200,250,156,270,203]
])

products = np.array(["Laptop","Headphone","Mobile"])

total_sales = sales.sum(axis=1)
print(total_sales)

dtotal_sales = sales.sum(axis=0)
print(dtotal_sales)

day_avg = sales.mean(axis=0)
print(day_avg)

print("Best selling product:",products[np.argmax(total_sales)])

consum = np.array([
    [2.1,1.8,1.5,2.8],
    [3.6,4.5,4.3,4.9],
    [6.9,9.6,6.6,6.7]
])

peak = np.max(consum)
peak_hour = np.argmax(consum)

print("Peak consumption:",peak)
print("Peak hour:",peak_hour)

avg_cons = np.mean(consum)
print("Average consumption:",avg_cons)
print("Variation:",np.std(consum))

h_rate = np.array([
    [72,76,79],
    [74,85,90],
    [73,82,78]
])

print("Average heart rate of each patient:",h_rate.mean(axis=0))

print("Highest reading for each patient:",h_rate.max(axis=0))

print("Find the reading above threshold value 80:",h_rate[h_rate>80])


import pandas as pd

data={
    "python":[78,85,94,82],
    "DSA":[19,45,67,73],
    "ADBMS":[74,97,78,88],
    "NT":[87,67,85,77]
}

df=pd.DataFrame(data)
print(df)

smarks = pd.Series([78,89,63,57])
print(smarks)

smarks = pd.Series(
    [78,89,63,57],
    index = ["Swara","Aarya","Katty","Sandy"]
)

print(smarks)

print(smarks[["Katty","Swara"]])
print(smarks["Katty"])

print(smarks.mean())
print(smarks.sum())
print(smarks.min())
print(smarks.max())

data = {
    "Stud_name":["Swara","Aarya","Katty","Sandy"],
    "Python":[78,85,94,82],
    "DSA":[19,45,67,73],
    "ADBMS":[74,97,78,88],
    "NT":[87,67,85,77]
}

df = pd.DataFrame(data)
print(df)

print(df.shape)
print(df.columns)
print(df.index)
print(df.dtypes)

print(df[["Stud_name","Python"]])

print(df.loc[0])
print(df.loc[0,"Python"])
print(df.loc[1:3])
print(df.loc[0:2])

df["Total"] = df["Python"]+df["DSA"]+df["ADBMS"]+df["NT"]
print(df)

df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)

df["Average"] = df[["Python","DSA","ADBMS","Net Tech"]].mean(axis=1)
print(df)


df = pd.read_csv("C:/Users/Nupur/Downloads/sales.csv")

df.head()

df.head()

df.tail()

print(df.shape)

df.info()

df.describe()

print(df["Category"].unique())

print(df['Category'].value_counts())

high = df[df['Price']>100]
print(high)

result = df[
    (df['Category']=='Electronics') &
    (df['Price']>100)
]

print(result)

sorted_df = df.sort_values(
    by = "Price",
    ascending=False
)

print(sorted_df)

sort_df = df.sort_values(
    by = ['Category','Price'],
    ascending=[True,False]
)

print(sort_df)


data = {
    "Name": ["Rohan","Harshita","Tanay","Chitra","Chitra"],
    "Marks": [78,65,None,85,85],
    "Attendance": [72,56,42,None,None]
}

df = pd.DataFrame(data)
print(df)

print(df.isnull())

df.isnull().sum()

clean_df = df.dropna()
clean_df

df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())

df

print(df.duplicated())

df = df.drop_duplicates()
df


import pandas as pd

df = pd.read_csv('C:/Users/Nupur/Downloads/sales.csv')

df

df['Revenue'] = df['Quantity'] * df['Price']
df

df['Price_Category'] = df['Price'].apply(
    lambda x:'Premium' if x>100
    else 'Medium' if x>=30
    else 'Budget'
)

df[['Product','Price','Price_Category']]

df['Discount'] = df['Price']*0.10
df['Disc_price'] = df['Price'] - df['Discount']

df[["Product",'Price','Discount','Disc_price']]


disc_rates = {
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    'Stationery':0.08
}

df["Discount_rates"] = df['Category'].map(disc_rates)

df['Final_price'] = (df["Price"]*(1-df['Discount_rates']))

df[["Product","Category",'Price','Discount_rates','Final_price']]


category_sales = df.groupby('Category')['Revenue'].sum()
category_sales

category_qty = df.groupby('Category')['Quantity'].sum()
category_qty


category_report = df.groupby('Category').agg(
    Total_ord = ('OrderID','count'),
    Total_qty = ('Quantity','sum'),
    Total_rev = ("Revenue",'sum'),
    Avg_order_revenue = ('Revenue','mean'),
    Avg_unit_price = ('Price','mean')
)

category_report.round(2)


print('Total Revenue:',df['Revenue'].sum())
print('Total quantity sold:',df['Quantity'].sum())
print('Average revenue per order:',df['Revenue'].mean())
print('Highest order revenue:',df['Revenue'].max())
print('Lowest order revenue:',df['Revenue'].min())
print('Total orders:',df['OrderID'].count())
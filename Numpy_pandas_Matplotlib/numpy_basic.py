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

filtered_df=df[df['Quantity']>=3]

print(filtered_df)

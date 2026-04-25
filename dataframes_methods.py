import pandas as pd

data = {
    'Order_ID': [101, 102, 103, 104, 105, 106, 107],
    'Customer': ['Amit', 'Riya', 'Amit', 'Karan', 'Riya', 'Amit', 'Sneha'],
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Laptop', 'Tablet', 'Mobile', 'Laptop'],
    'Price': [50000, 20000, 15000, 52000, 16000, 21000, None],
    'City': ['Mumbai', 'Delhi', 'Mumbai', 'Pune', 'Delhi', 'Mumbai', 'Pune']
}

df = pd.DataFrame(data)
print(df)

#Q1: Which customer placed the most orders?
ans1=df['Customer'].value_counts()
print(ans1)

#Q2: Sort all orders by price (highest to lowest)
ans2=df['Price'].sort_values(ascending=False)
print(ans2)


#Q3: Rank customers based on their order price
ans3=df['Price'].rank(ascending=False)
df['Rank'] = df['Price'].rank(ascending=False)
df
# print(ans3)


# #Q4: Make Customer as index
# ans4=df['Customer'].set_index()
df.set_index('Customer', inplace=True)
df
# print(ans4)
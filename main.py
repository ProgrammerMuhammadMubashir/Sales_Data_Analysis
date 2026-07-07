import pandas as pd
import numpy as np

df=pd.read_csv("data.csv")

#Examining Data
# 3 rows ,7 columns
# print(df.head(5)) 
# We will examine each column one by one

#There are some exact duplicate stuff
# print(df.duplicated()) #There are 8 Duplicate rows
df.drop_duplicates(inplace=True)
# print(df.count()) # 310-8=302


#OrderID

print(df.columns) # Name all columns
#There is no duplicate in orderID , but we need to sort it
df.sort_values("OrderID",inplace=True)
df.set_index("OrderID",inplace=True)

#Product
#The product names are redundant , no matter, but there is problem in their cases.so we will equalize whole case to lower case and remove whitespaces
df["Product"]=df["Product"].str.strip()
df["Product"]=df["Product"].str.title()
# print(df)


#Category
# print(df["Category"].isna().sum()) # There are 17 missing values
#filling missing category with most occuring 
df.fillna({"Category":df["Category"].mode()[0]},inplace=True)
df["Category"]=df["Category"].str.strip()
df["Category"]=df["Category"].str.title()

# print(df.head(5))


#Quantity
#There are some -ve quantity values ,we would make it positive
# print(df["Quantity"].where(lambda x:x<0).count()) # 5 rows has negative values

df["Quantity"]=df["Quantity"].abs().astype("Int32") # Make negative values positive


#UnitPrice
#Handling missing values
df.fillna({"UnitPrice":df["UnitPrice"].mean()},inplace=True) # Changing missing values to average one
#Having a unit price of greather than $157 dollar(mean) is not possible,anytime soon , so greate are an outlier value which we would repalce with mean of all prices.
median = df["UnitPrice"].median()
df["UnitPrice"] = df["UnitPrice"].apply(lambda x: median if x > 3 * median else x)
df["UnitPrice"]=df["UnitPrice"].round(1)

# print(df["UnitPrice"])

#Order date  : The date formats are incosistent in broader way , make them same

df["OrderDate"]=pd.to_datetime(df["OrderDate"] ,format="mixed")

# Customer : So where the customer isn't present , we will just drop the row

# print(df["Customer"].isna().sum()) # 15 rows have NaN values
df.dropna(inplace=True)

# print(df)



#Analysis

#Total Revenue by Product category
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
Total_revenue=df.groupby("Category")["Revenue"].sum().astype(int)
print(f"""
The Total Revenue by Product category is:
\n
      {Total_revenue}
      """)

# Top 5 best-selling products by total quantity sold
topFive=df.groupby("Product")["Quantity"].sum().astype("Int32")
topFive_actual=topFive.nlargest(5,keep="first")
print(f"""
The Top 5 Best selling Products on basis of qunatity sold are:
\n
      {topFive_actual}
      """)

# Monthly total 
monthly_Total=df.set_index("OrderDate").resample("ME").agg({"Revenue":"sum"}).rename(columns={"Revenue": "totalRevenue"}).reset_index()
monthly_Total["OrderDate"]=monthly_Total["OrderDate"].dt.month_name()
monthly_Total=monthly_Total.rename(columns={"OrderDate":"Month"})

print(f"""
The monthly total revenue is:
\n
{monthly_Total}""")



df.to_csv("CleanData.csv", encoding="utf-8")



#Matplotlib visualization
import matplotlib.pyplot as plt
# Monthly total
monthly_Total_month=monthly_Total["Month"]
monthly_Total_revenue=monthly_Total["totalRevenue"]

plt.plot(monthly_Total_month,monthly_Total_revenue,
         marker="o",
         markersize=9,
         markerfacecolor='orange',
         markeredgecolor="black",
         color="Indigo",
         linewidth=2.5,
         linestyle="-",
         )
plt.title("Montly Revenue of Company",fontsize=20,color="Green",fontweight="bold",pad=15)
plt.xlabel("Months",labelpad=15)
plt.ylabel("Revenue (ind dollars)",labelpad=15)
plt.grid(True,linewidth=0.8,color="#dbdbdb",linestyle="--")
plt.show()

#topFive
prod=topFive_actual.index.to_list()
quantity=topFive_actual.values.tolist()


plt.plot(prod,quantity,
         marker="o",
         markersize=9,
         markerfacecolor='orange',
         markeredgecolor="black",
         color="Indigo",
         linewidth=2.5,
         linestyle="-",
         )
plt.title("Top Five Products",fontsize=20,color="Green",fontweight="bold",pad=15)
plt.xlabel("Product Name",labelpad=15)
plt.ylabel("Quantity",labelpad=15)
plt.grid(True,linewidth=0.8,color="#dbdbdb",linestyle="--")
plt.show()

#totalRevenue by category
cata=Total_revenue.index.to_list()
revenue=Total_revenue.values.tolist()


plt.plot(cata,revenue,
         marker="o",
         markersize=9,
         markerfacecolor='orange',
         markeredgecolor="black",
         color="Indigo",
         linewidth=2.5,
         linestyle="-",
         )
plt.title("Top Five Products",fontsize=20,color="Green",fontweight="bold",pad=15)
plt.xlabel("Category",labelpad=15)
plt.ylabel("Revenue (in dollars)",labelpad=15)
plt.grid(True,linewidth=0.8,color="#dbdbdb",linestyle="--")
plt.show()
import pandas as pd
# load orders dataset
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv" )
print("  ")

print("orders dataset ")
print("  ")

print(orders.isnull().sum())

print("\n--------------------------")

reviews = pd.read_csv("dataset/Raw/olist_order_reviews_dataset.csv" )
print("  ")
print("reviews dataset ")
print("  ")
print(reviews.isnull().sum())

print("\n--------------------------")

products = pd.read_csv("dataset/Raw/olist_products_dataset.csv" )
print("  ")
print("products dataset ")
print("  ")
print(products.isnull().sum())


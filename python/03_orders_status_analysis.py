
import pandas as pd

# Load orders dataset
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv")

# Count orders by status
print("ORDER STATUS COUNT")
print(orders["order_status"].value_counts())

print("\n----------------------------")

# Calculate percentage of each status
print("ORDER STATUS PERCENTAGE")
print(
    orders["order_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\n----------------------------")

# Check missing delivery dates by order status
print("MISSING DELIVERY DATES BY STATUS")

print(
    orders.groupby("order_status")[
        ["order_delivered_carrier_date",
         "order_delivered_customer_date"]
    ].apply(lambda x: x.isnull().sum())
)

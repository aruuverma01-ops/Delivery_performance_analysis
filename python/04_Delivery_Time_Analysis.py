# Three main questions 

# 1. Customer ko order deliver hone mein average kitne din lagte hain?
# 2. Kitne orders estimated date se pehle ya time par deliver hue?
# 3. Kitne orders late deliver hue?


import pandas as pd

# Load dataset
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv")

# Convert date columns into datetime format
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Keep only delivered orders with valid dates
delivered = orders[
    (orders["order_status"] == "delivered") &
    (orders["order_delivered_customer_date"].notna()) &
    (orders["order_estimated_delivery_date"].notna()) &
    (orders["order_purchase_timestamp"].notna())
].copy()

# Calculate actual delivery days
delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Calculate delay days
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# Identify late and on-time deliveries
delivered["delivery_result"] = delivered["delay_days"].apply(
    lambda days: "Late" if days > 0 else "On Time"
)

# Display results
print("DELIVERY TIME ANALYSIS")

print("\nAverage Delivery Days:")
print(round(delivered["delivery_days"].mean(), 2))

print("\nOn-Time and Late Deliveries:")
print(delivered["delivery_result"].value_counts())

print("\nDelivery Result Percentage:")
print(
    delivered["delivery_result"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nAverage Delay Days:")
print(round(delivered.loc[delivered["delay_days"] > 0, "delay_days"].mean(), 2))

print("\nTotal Orders Used:")
print(len(delivered))

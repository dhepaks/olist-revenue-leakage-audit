import os
import pandas as pd

# 0. Load the orders dataset
folder_path = r"/Users/dhepaksomu/Downloads/olist"
orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))

# 1. Keep only delivered orders
delivered = orders[orders["order_status"] == "delivered"].copy()

# 2. Convert date columns from text to actual dates
delivered["order_delivered_customer_date"] = pd.to_datetime(delivered["order_delivered_customer_date"])
delivered["order_estimated_delivery_date"] = pd.to_datetime(delivered["order_estimated_delivery_date"])

# 3. Calculate delay in days (Positive = Late, Negative = Early)
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# 4. Flag late orders
delivered["is_late"] = delivered["delay_days"] > 0

print("Total Delivered Orders:", len(delivered))
print("Total Late Orders:", delivered["is_late"].sum())
print("Late Delivery %:", round(delivered["is_late"].mean() * 100, 2), "%")
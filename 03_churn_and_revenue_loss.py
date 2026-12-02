import os
import pandas as pd

folder_path = r"/Users/dhepaksomu/Downloads/olist"

# 0. Load required tables
orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(folder_path, "olist_customers_dataset.csv"))
items = pd.read_csv(os.path.join(folder_path, "olist_order_items_dataset.csv"))

# 1. Filter delivered orders & flag late deliveries
delivered = orders[orders["order_status"] == "delivered"].copy()
delivered["order_purchase_timestamp"] = pd.to_datetime(delivered["order_purchase_timestamp"])
delivered["order_delivered_customer_date"] = pd.to_datetime(delivered["order_delivered_customer_date"])
delivered["order_estimated_delivery_date"] = pd.to_datetime(delivered["order_estimated_delivery_date"])
delivered["is_late"] = delivered["order_delivered_customer_date"] > delivered["order_estimated_delivery_date"]

# 2. Pre-aggregate item revenue per order (prevents duplicate rows)
order_revenue = items.groupby("order_id")["price"].sum().reset_index()

# 3. Merge orders + unique customers + revenue
df = delivered.merge(customers[["customer_id", "customer_unique_id"]], on="customer_id", how="left")
df = df.merge(order_revenue, on="order_id", how="left")

# 4. Sort chronologically per customer and number their orders (1st, 2nd, 3rd...)
df = df.sort_values(["customer_unique_id", "order_purchase_timestamp"])
df["order_number"] = df.groupby("customer_unique_id").cumcount() + 1

# 5. Track how many total orders each customer ever placed
total_orders = df.groupby("customer_unique_id")["order_id"].count().rename("total_orders")
df = df.merge(total_orders, on="customer_unique_id")

# 6. Isolate every customer's VERY FIRST order and check if they ever returned
first_orders = df[df["order_number"] == 1].copy()
first_orders["returned"] = first_orders["total_orders"] > 1

# 7. Compare Repeat Rate: On-Time vs Late 1st Order
summary = first_orders.groupby("is_late").agg(
    customers=("customer_unique_id", "count"),
    repeat_rate_pct=("returned", lambda x: round(x.mean() * 100, 2)),
    avg_order_value=("price", lambda x: round(x.mean(), 2))
)
# 8. Quantify exact repeat-buyer churn revenue loss
late_first_buyers = summary.loc[True, "customers"]
rate_gap = (summary.loc[False, "repeat_rate_pct"] - summary.loc[True, "repeat_rate_pct"]) / 100
lost_repeat_buyers = round(late_first_buyers * rate_gap)
lost_repeat_revenue = round(lost_repeat_buyers * summary.loc[True, "avg_order_value"], 2)

print(f"\nLost Repeat Buyers: {lost_repeat_buyers} | Lost 2nd-Order Revenue: R$ {lost_repeat_revenue}")
print(summary)
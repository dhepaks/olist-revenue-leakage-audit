import os
import pandas as pd

folder_path = r"/Users/dhepaksomu/Downloads/olist"

# 0. Load orders and items
orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))
items = pd.read_csv(os.path.join(folder_path, "olist_order_items_dataset.csv"))

# 1. Flag late delivered orders
delivered = orders[orders["order_status"] == "delivered"].copy()
delivered["order_delivered_customer_date"] = pd.to_datetime(delivered["order_delivered_customer_date"])
delivered["order_estimated_delivery_date"] = pd.to_datetime(delivered["order_estimated_delivery_date"])
delivered["is_late"] = delivered["order_delivered_customer_date"] > delivered["order_estimated_delivery_date"]

# 2. Link each order to its seller(s) (drop duplicates if a seller has 2 items in same order)
order_sellers = items[["order_id", "seller_id"]].drop_duplicates()
df = delivered.merge(order_sellers, on="order_id", how="inner")

# 3. Group by seller to count total orders vs late orders
seller_perf = df.groupby("seller_id").agg(
    total_orders=("order_id", "count"),
    late_orders=("is_late", "sum")
).reset_index()

seller_perf["late_rate_pct"] = round((seller_perf["late_orders"] / seller_perf["total_orders"]) * 100, 1)

# 4. Sort by highest number of late orders and check concentration
seller_perf = seller_perf.sort_values("late_orders", ascending=False)
total_late_instances = seller_perf["late_orders"].sum()
seller_perf["cum_late_share_pct"] = round((seller_perf["late_orders"].cumsum() / total_late_instances) * 100, 1)

print("Total active sellers:", len(seller_perf))
print("Top 50 sellers account for what % of all late deliveries?:", seller_perf.head(50)["late_orders"].sum() / total_late_instances * 100)
print("\nTop 10 Worst Offending Sellers:")
print(seller_perf.head(10).to_string(index=False))
import os
import pandas as pd

folder_path = r"/Users/dhepaksomu/Downloads/olist"

# Load the 4 core tables
orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(folder_path, "olist_customers_dataset.csv"))
items = pd.read_csv(os.path.join(folder_path, "olist_order_items_dataset.csv"))
reviews = pd.read_csv(os.path.join(folder_path, "olist_order_reviews_dataset.csv"))

# Print row and column counts
print("Orders:", orders.shape)
print("Customers:", customers.shape)
print("Items:", items.shape)
print("Reviews:", reviews.shape)
import numpy as np

print("==================================================")
print("🛒 E-COMMERCE SALES TRACKER (NumPy Mini Project 2)")
print("==================================================\n")

# BLOCK 1: Data Creation
np.random.seed(45)
# 7 Days, 3 Products ki daily sales units (10 se 50 ke darmiyan)
sales = np.random.randint(10, 50, size=(7, 3))
print("--- BLOCK 1: Weekly Sales Matrix (7 Days x 3 Products) ---")
print(sales)


print("\n--- BLOCK 2: Weekend Sales (Last 2 Days) ---")

weekend_sales = sales[-2:, :]
print(weekend_sales)




print("\n--- BLOCK 3: Total Revenue Calculation ---")

prices = np.array([300, 800, 50])
daily_revenue = sales * prices
print("Daily Revenue Matrix ($):\n", daily_revenue)
print("\n--- BLOCK 4: Sales Analytics (Axis) ---")

total_per_product = np.sum(sales, axis=0)
grand_total_revenue = np.sum(daily_revenue)

print("Total units sold (Mobile, Laptop, Headphones):", total_per_product)
print(f"Haftay ki Total Kamai: ${grand_total_revenue}")

print("\n--- BLOCK 5: Low Sales Target Alert (< 15 Units) ---")

low_sales_mask = sales < 15
print("Target miss krne wale din aur products ki sales:", sales[low_sales_mask])

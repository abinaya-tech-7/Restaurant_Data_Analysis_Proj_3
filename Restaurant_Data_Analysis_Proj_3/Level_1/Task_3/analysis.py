
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

print("First 5 Records:")
print(df.head())

# Count restaurants in each price range
price_counts = df['Price range'].value_counts().sort_index()

print("\nRestaurant Count by Price Range:")
print(price_counts)

# Calculate percentage of restaurants
total_restaurants = len(df)

price_percentage = (price_counts / total_restaurants) * 100

print("\nPercentage of Restaurants in Each Price Range:")
print(price_percentage.round(2))

# Create bar chart
plt.figure(figsize=(8, 5))

price_counts.plot(kind='bar', color='skyblue')

plt.title("Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()

# Create output folder
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)

# Save chart
plt.savefig(os.path.join(output_folder, "price_range_distribution.png"))
plt.show()

# Display final summary
print("\nTask 3 Summary")

for price_range, count in price_counts.items():
    percentage = price_percentage[price_range]
    print(f"Price Range {price_range}: {count} restaurants ({percentage:.2f}%)")

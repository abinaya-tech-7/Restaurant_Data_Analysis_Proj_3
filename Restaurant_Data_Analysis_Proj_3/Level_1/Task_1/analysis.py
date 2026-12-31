
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

# Display first 5 rows
print(df.head())

# Display column names
print(df.columns)

# Count the most common cuisines
cuisine_counts = df['Cuisines'].dropna().str.split(',').explode().str.strip()

# Find top 3 cuisines
top_3 = cuisine_counts.value_counts().head(3)

print("\nTop 3 Cuisines:")
print(top_3)

# Calculate total restaurants
total_restaurants = len(df)

# Calculate percentage
percentage = (top_3 / total_restaurants) * 100

print("\nCuisine Percentage:")
print(percentage.round(2))

# Visualize top 3 cuisines
plt.figure(figsize=(8, 5))

top_3.plot(kind='bar', color='skyblue')

plt.title("Top 3 Most Common Cuisines")
plt.xlabel("Cuisine")
plt.ylabel("Number of Restaurants")

plt.xticks(rotation=0)
plt.tight_layout()

# Create output folder
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)

# Save chart
plt.savefig(os.path.join(output_folder, "top_3_cuisines.png"))

plt.show()

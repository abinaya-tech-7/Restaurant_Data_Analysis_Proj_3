
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

print("First 5 Records:")
print(df.head())

# Count restaurants with and without online delivery
delivery_counts = df['Has Online delivery'].value_counts()

print("\nOnline Delivery Count:")
print(delivery_counts)

# Calculate online delivery percentage
total_restaurants = len(df)

delivery_percentage = (delivery_counts / total_restaurants) * 100

print("\nOnline Delivery Percentage:")
print(delivery_percentage.round(2))

# Calculate average ratings
average_ratings = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("\nAverage Ratings:")
print(average_ratings.round(2))

# Display rating comparison
print("\nRating Comparison:")
print("With Online Delivery:", round(average_ratings.get('Yes', 0), 2))
print("Without Online Delivery:", round(average_ratings.get('No', 0), 2))

# Create output folder
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)

# Plot online delivery distribution
plt.figure(figsize=(7, 5))

delivery_counts.plot(kind='bar', color=['skyblue', 'orange'])

plt.title("Online Delivery Distribution")
plt.xlabel("Online Delivery")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()

# Save first chart
plt.savefig(os.path.join(output_folder, "online_delivery_distribution.png"))
plt.show()

# Plot average rating comparison
plt.figure(figsize=(7, 5))

average_ratings.plot(kind='bar', color=['green', 'orange'])

plt.title("Average Ratings With and Without Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()

# Save second chart
plt.savefig(os.path.join(output_folder, "online_delivery_ratings.png"))
plt.show()

# Display final summary
print("\nTask 4 Summary")

for status, count in delivery_counts.items():
    percentage = delivery_percentage[status]
    print(f"{status}: {count} restaurants ({percentage:.2f}%)")

print("\nAverage Rating Comparison:")
print(average_ratings.round(2))

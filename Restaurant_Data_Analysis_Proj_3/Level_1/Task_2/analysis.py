
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

print("First 5 Records:")
print(df.head())

# Count restaurants in each city
city_counts = df['City'].value_counts()

print("\nTop 10 Cities:")
print(city_counts.head(10))

# Find city with highest number of restaurants
highest_city = city_counts.idxmax()
highest_count = city_counts.max()

print("\nCity with Highest Number of Restaurants:")
print(highest_city)
print("Number of Restaurants:", highest_count)

# Calculate average rating for each city
city_ratings = df.groupby('City')['Aggregate rating'].mean()

print("\nAverage Rating for Each City:")
print(city_ratings.sort_values(ascending=False).round(2))

# Find city with highest average rating
highest_rating_city = city_ratings.idxmax()
highest_rating = city_ratings.max()

print("\nCity with Highest Average Rating:")
print(highest_rating_city)
print("Average Rating:", round(highest_rating, 2))

# Create output folder
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)

# Plot top 10 cities by restaurant count
plt.figure(figsize=(10, 5))
city_counts.head(10).plot(kind='bar', color='skyblue')

plt.title("Top 10 Cities by Number of Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# Save first chart
plt.savefig(os.path.join(output_folder, "top_10_cities.png"))
plt.show()

# Plot top 10 cities by average rating
top_rated_cities = city_ratings.sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 5))
top_rated_cities.plot(kind='bar', color='orange')

plt.title("Top 10 Cities by Average Restaurant Rating")
plt.xlabel("City")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# Save second chart
plt.savefig(os.path.join(output_folder, "top_10_city_ratings.png"))
plt.show()

# Display final summary
print("\nTask 2 Summary")
print("City with most restaurants:", highest_city)
print("Total restaurants:", highest_count)
print("City with highest average rating:", highest_rating_city)
print("Highest average rating:", round(highest_rating, 2))

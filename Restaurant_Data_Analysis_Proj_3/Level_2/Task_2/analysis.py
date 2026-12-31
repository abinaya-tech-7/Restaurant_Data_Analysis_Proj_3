
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")# Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Remove missing cuisine values
df = df.dropna(subset=["Cuisines"])

# Find most common cuisine combinations
cuisine_counts = df["Cuisines"].value_counts()

print("Top 10 Most Common Cuisine Combinations:")
print(cuisine_counts.head(10))

# Calculate average rating for each cuisine combination
average_ratings = df.groupby("Cuisines")["Aggregate rating"].mean()

# Combine frequency and ratings
cuisine_analysis = pd.DataFrame({
    "Count": cuisine_counts,
    "Average Rating": average_ratings
})

cuisine_analysis = cuisine_analysis.dropna()
cuisine_analysis = cuisine_analysis.sort_values(
    by="Count", ascending=False
)

print("\nCuisine Combination Rating Analysis:")
print(cuisine_analysis.head(10).round(2))

# Plot top 10 common cuisine combinations
top_cuisines = cuisine_counts.head(10)

plt.figure(figsize=(12, 6))
top_cuisines.plot(kind="bar", color="skyblue")

plt.title("Top 10 Most Common Cuisine Combinations")
plt.xlabel("Cuisine Combinations")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "top_cuisine_combinations.png"))
plt.show()

# Plot average ratings
top_ratings = cuisine_analysis.head(10)

plt.figure(figsize=(12, 6))
top_ratings["Average Rating"].plot(
    kind="bar", color="orange"
)

plt.title("Average Ratings of Top 10 Cuisine Combinations")
plt.xlabel("Cuisine Combinations")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "cuisine_ratings.png"))
plt.show()

# Final summary
print("\nTask 2 Summary")
print("Most Common Cuisine Combinations:")
print(cuisine_counts.head(5))

print("\nHighest Rated Cuisine Combinations:")
print(
    average_ratings.sort_values(ascending=False).head(5).round(2)
)

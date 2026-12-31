
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

print("First 5 Records:")
print(df.head())

# Analyze aggregate rating distribution
ratings = df['Aggregate rating'].dropna()

print("\nRating Distribution:")
print(ratings.value_counts().sort_index())

# Divide ratings into ranges
rating_ranges = pd.cut(
    ratings,
    bins=[0, 1, 2, 3, 4, 5],
    include_lowest=True,
    labels=['0-1', '1-2', '2-3', '3-4', '4-5']
)

# Count restaurants in each rating range
rating_counts = rating_ranges.value_counts().sort_index()

print("\nRestaurants in Each Rating Range:")
print(rating_counts)

# Find the most common rating range
common_range = rating_counts.idxmax()
common_count = rating_counts.max()

print("\nMost Common Rating Range:")
print(common_range)
print("Number of Restaurants:", common_count)

# Calculate average number of votes
average_votes = df['Votes'].mean()

print("\nAverage Number of Votes:")
print(round(average_votes, 2))

# Create output folder
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)

# Plot rating distribution
plt.figure(figsize=(8, 5))

rating_counts.plot(kind='bar', color='skyblue')

plt.title("Restaurant Rating Distribution")
plt.xlabel("Rating Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "rating_distribution.png"))
plt.show()

# Plot votes distribution
plt.figure(figsize=(8, 5))

plt.hist(df['Votes'].dropna(), bins=20, color='orange', edgecolor='black')

plt.title("Distribution of Restaurant Votes")
plt.xlabel("Number of Votes")
plt.ylabel("Number of Restaurants")
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "votes_distribution.png"))
plt.show()

# Display final summary
print("\nTask 1 Summary")
print("Most Common Rating Range:", common_range)
print("Restaurants in This Range:", common_count)
print("Average Number of Votes:", round(average_votes, 2))

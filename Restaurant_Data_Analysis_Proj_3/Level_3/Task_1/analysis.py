
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

# Step 2: Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Step 3: Check required columns
required_columns = ["Aggregate rating", "Votes"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError("Missing column: " + column)

# Step 4: Clean data
df["Aggregate rating"] = pd.to_numeric(
    df["Aggregate rating"], errors="coerce"
)

df["Votes"] = pd.to_numeric(
    df["Votes"], errors="coerce"
)

df = df.dropna(
    subset=["Aggregate rating", "Votes"]
)

# Step 5: Identify positive and negative ratings
positive = df[df["Aggregate rating"] >= 4]
negative = df[
    (df["Aggregate rating"] > 0) &
    (df["Aggregate rating"] <= 2)
]
average = df[
    (df["Aggregate rating"] > 2) &
    (df["Aggregate rating"] < 4)
]

print("\nRESTAURANT RATING ANALYSIS")

print("\nPositive Ratings:", len(positive))
print("Average Ratings:", len(average))
print("Negative Ratings:", len(negative))

# Step 6: Calculate average rating
average_rating = df["Aggregate rating"].mean()

print("\nOverall Average Rating:",
      round(average_rating, 2))

# Step 7: Analyze votes and ratings
correlation = df[
    ["Votes", "Aggregate rating"]
].corr().iloc[0, 1]

print("\nVotes and Rating Correlation:",
      round(correlation, 3))

if correlation > 0:
    print("Votes and ratings have a positive relationship.")
elif correlation < 0:
    print("Votes and ratings have a negative relationship.")
else:
    print("No linear relationship found.")

# Step 8: Plot positive and negative ratings
rating_counts = pd.Series({
    "Positive": len(positive),
    "Average": len(average),
    "Negative": len(negative)
})

plt.figure(figsize=(8, 5))
rating_counts.plot(kind="bar")

plt.title("Restaurant Rating Categories")
plt.xlabel("Rating Category")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "rating_categories.png")
)
plt.show()

# Step 9: Plot votes and ratings relationship
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Votes"],
    df["Aggregate rating"],
    alpha=0.5
)

plt.title("Votes vs Restaurant Ratings")
plt.xlabel("Number of Votes")
plt.ylabel("Aggregate Rating")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "votes_rating.png")
)
plt.show()

# Step 10: Final summary
print("\nLEVEL 3 - TASK 1 SUMMARY")

print("Total Restaurants:", len(df))
print("Positive Ratings:", len(positive))
print("Negative Ratings:", len(negative))
print("Average Rating:", round(average_rating, 2))
print("Votes-Rating Correlation:", round(correlation, 3))

print("\nRestaurant Analysis Completed Successfully!")

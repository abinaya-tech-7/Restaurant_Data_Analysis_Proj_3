
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

# Step 2: Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Step 3: Check required columns
required_columns = ["Restaurant Name", "Votes", "Aggregate rating"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Step 4: Clean data
df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")
df["Aggregate rating"] = pd.to_numeric(
    df["Aggregate rating"], errors="coerce"
)

df = df.dropna(
    subset=["Restaurant Name", "Votes", "Aggregate rating"]
)

# Step 5: Find restaurants with highest votes
highest_votes = df.sort_values(
    by="Votes", ascending=False
).head(10)

print("\nTOP 10 RESTAURANTS WITH HIGHEST VOTES")
print(highest_votes[
    ["Restaurant Name", "Votes", "Aggregate rating"]
].to_string(index=False))

# Step 6: Find restaurants with lowest votes
lowest_votes = df.sort_values(
    by="Votes", ascending=True
).head(10)

print("\nTOP 10 RESTAURANTS WITH LOWEST VOTES")
print(lowest_votes[
    ["Restaurant Name", "Votes", "Aggregate rating"]
].to_string(index=False))

# Step 7: Calculate correlation
correlation = df["Votes"].corr(df["Aggregate rating"])

print("\nVOTES AND RATING CORRELATION:", round(correlation, 3))

# Step 8: Interpret correlation
if correlation > 0:
    print("There is a positive correlation between votes and ratings.")
elif correlation < 0:
    print("There is a negative correlation between votes and ratings.")
else:
    print("There is no linear correlation between votes and ratings.")

# Step 9: Plot highest votes
plt.figure(figsize=(12, 6))

plt.barh(
    highest_votes["Restaurant Name"],
    highest_votes["Votes"]
)

plt.xlabel("Number of Votes")
plt.ylabel("Restaurant Name")
plt.title("Top 10 Restaurants with Highest Votes")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "highest_votes.png")
)
plt.show()

# Step 10: Plot votes and ratings correlation
plt.figure(figsize=(10, 6))

plt.scatter(
    df["Votes"],
    df["Aggregate rating"],
    alpha=0.5
)

plt.xlabel("Number of Votes")
plt.ylabel("Aggregate Rating")
plt.title("Correlation Between Votes and Restaurant Ratings")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "votes_rating_correlation.png")
)
plt.show()

# Step 11: Save results
highest_votes.to_csv(
    os.path.join(output_folder, "highest_votes.csv"),
    index=False
)

lowest_votes.to_csv(
    os.path.join(output_folder, "lowest_votes.csv"),
    index=False
)

# Step 12: Final summary
print("\nLEVEL 3 - TASK 2 SUMMARY")
print("Total Restaurants:", len(df))
print("Highest Votes:", int(df["Votes"].max()))
print("Lowest Votes:", int(df["Votes"].min()))
print("Correlation:", round(correlation, 3))

print("\nVotes Analysis Completed Successfully!")

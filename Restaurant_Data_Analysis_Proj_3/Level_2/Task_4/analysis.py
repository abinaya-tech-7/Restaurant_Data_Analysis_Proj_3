
import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

# Step 2: Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Step 3: Check required columns
required_columns = [
    "Restaurant Name",
    "Aggregate rating",
    "Votes"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Step 4: Clean dataset
df = df.dropna(subset=["Restaurant Name"])

df["Aggregate rating"] = pd.to_numeric(
    df["Aggregate rating"], errors="coerce"
)

df["Votes"] = pd.to_numeric(
    df["Votes"], errors="coerce"
).fillna(0)

# Step 5: Identify restaurant chains
restaurant_chains = df.groupby(
    "Restaurant Name"
).agg(
    Outlet_Count=("Restaurant Name", "count"),
    Average_Rating=("Aggregate rating", "mean"),
    Total_Votes=("Votes", "sum")
)

# Select restaurants with multiple outlets
chains = restaurant_chains[
    restaurant_chains["Outlet_Count"] > 1
].copy()

chains = chains.sort_values(
    by="Outlet_Count",
    ascending=False
)

print("\nRestaurant Chains Analysis")

print("\nTotal Restaurant Chains:",
      len(chains))

print("\nTop 10 Restaurant Chains:")
print(chains.head(10).round(2))

# Step 6: Analyze ratings
print("\nAverage Ratings of Top Restaurant Chains:")

top_rated = chains.sort_values(
    by="Average_Rating",
    ascending=False
).head(10)

print(top_rated[
    ["Outlet_Count", "Average_Rating"]
].round(2))

# Step 7: Analyze popularity
print("\nMost Popular Restaurant Chains:")

popular_chains = chains.sort_values(
    by="Total_Votes",
    ascending=False
).head(10)

print(popular_chains[
    ["Outlet_Count", "Total_Votes"]
])

# Step 8: Plot top restaurant chains
plt.figure(figsize=(12, 6))

chains.head(10)["Outlet_Count"].plot(
    kind="bar",
    color="skyblue"
)

plt.title("Top 10 Restaurant Chains by Outlet Count")
plt.xlabel("Restaurant Name")
plt.ylabel("Number of Outlets")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "top_restaurant_chains.png")
)

plt.show()

# Step 9: Plot average ratings
plt.figure(figsize=(12, 6))

top_rated["Average_Rating"].plot(
    kind="bar",
    color="orange"
)

plt.title("Average Ratings of Restaurant Chains")
plt.xlabel("Restaurant Name")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "chain_ratings.png")
)

plt.show()

# Step 10: Plot popularity
plt.figure(figsize=(12, 6))

popular_chains["Total_Votes"].plot(
    kind="bar",
    color="green"
)

plt.title("Popularity of Restaurant Chains")
plt.xlabel("Restaurant Name")
plt.ylabel("Total Votes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "chain_popularity.png")
)

plt.show()

# Step 11: Final summary
print("\nTask 4 Summary")

print("Total Restaurant Chains:", len(chains))

print("\nMost Widespread Restaurant Chain:")
if len(chains) > 0:
    print(chains["Outlet_Count"].idxmax())

print("\nMost Popular Restaurant Chain:")
if len(chains) > 0:
    print(chains["Total_Votes"].idxmax())

print("\nRestaurant Chains Analysis Completed Successfully!")

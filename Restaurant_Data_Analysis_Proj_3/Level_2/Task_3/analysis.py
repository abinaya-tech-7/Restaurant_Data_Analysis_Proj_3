
import pandas as pd
import matplotlib.pyplot as plt
import folium
from folium.plugins import MarkerCluster
import os

# Step 1: Load dataset
df = pd.read_csv(r"D:\Data_Analysis\Dataset\Dataset .csv")

# Step 2: Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Step 3: Check required columns
required_columns = ["Latitude", "Longitude"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Step 4: Remove missing coordinate values
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")

df = df.dropna(subset=["Latitude", "Longitude"])

# Step 5: Remove invalid coordinates
df = df[
    df["Latitude"].between(-90, 90) &
    df["Longitude"].between(-180, 180)
].copy()

print("Total Restaurant Locations:", len(df))

# Step 6: Identify geographic clusters
df["Lat_Area"] = df["Latitude"].round(2)
df["Lon_Area"] = df["Longitude"].round(2)

df["Cluster"] = df.groupby(
    ["Lat_Area", "Lon_Area"]
).ngroup()

# Display cluster information
print("\nRestaurant Cluster Analysis:")

cluster_counts = df["Cluster"].value_counts()

print(cluster_counts.head(10))

print("\nNumber of Geographic Clusters:",
      df["Cluster"].nunique())

# Step 7: Create interactive restaurant map
center_lat = df["Latitude"].mean()
center_lon = df["Longitude"].mean()

restaurant_map = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=12
)

marker_cluster = MarkerCluster().add_to(restaurant_map)

for _, row in df.iterrows():
    folium.Marker(
        location=[
            row["Latitude"],
            row["Longitude"]
        ],
        popup=f"Cluster: {row['Cluster']}"
    ).add_to(marker_cluster)

# Save interactive map
restaurant_map.save(
    os.path.join(
        output_folder,
        "restaurant_location_map.html"
    )
)

# Step 8: Plot restaurant locations and clusters
plt.figure(figsize=(12, 7))

scatter = plt.scatter(
    df["Longitude"],
    df["Latitude"],
    c=df["Cluster"],
    cmap="rainbow",
    s=15
)

plt.title("Geographic Analysis of Restaurant Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.colorbar(scatter, label="Cluster Number")
plt.grid(True)
plt.tight_layout()

# Save graph
plt.savefig(
    os.path.join(
        output_folder,
        "restaurant_clusters.png"
    )
)

plt.show()

# Step 9: Display top 10 restaurant areas
print("\nTop 10 Restaurant Areas:")

print(cluster_counts.head(10))

# Step 10: Final summary
print("\nTask 3 Summary")
print("Total Restaurants:", len(df))
print("Total Geographic Clusters:", df["Cluster"].nunique())

print("\nGeographic Analysis Completed Successfully!")

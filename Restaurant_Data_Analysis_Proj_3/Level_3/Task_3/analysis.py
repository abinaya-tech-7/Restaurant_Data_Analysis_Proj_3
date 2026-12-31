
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
    "Price range",
    "Has Online delivery",
    "Has Table booking"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Step 4: Clean data
df["Price range"] = pd.to_numeric(
    df["Price range"], errors="coerce"
)

df = df.dropna(subset=required_columns).copy()

# Step 5: Display price range information
print("\nPRICE RANGE ANALYSIS")
print(df["Price range"].value_counts().sort_index())

# Step 6: Calculate online delivery percentage
online_delivery = pd.crosstab(
    df["Price range"],
    df["Has Online delivery"]
)

online_percentage = (
    df.assign(
        Online=df["Has Online delivery"].astype(str).str.strip().str.lower()
    )
    .groupby("Price range")["Online"]
    .apply(lambda x: (x == "yes").mean() * 100)
)

# Step 7: Calculate table booking percentage
table_booking = (
    df.assign(
        Booking=df["Has Table booking"].astype(str).str.strip().str.lower()
    )
    .groupby("Price range")["Booking"]
    .apply(lambda x: (x == "yes").mean() * 100)
)

# Step 8: Display results
print("\nONLINE DELIVERY BY PRICE RANGE")
print(online_delivery)

print("\nONLINE DELIVERY PERCENTAGE")
print(online_percentage.round(2))

print("\nTABLE BOOKING PERCENTAGE")
print(table_booking.round(2))

# Step 9: Create comparison table
comparison = pd.DataFrame({
    "Online Delivery (%)": online_percentage,
    "Table Booking (%)": table_booking
})

print("\nPRICE RANGE VS SERVICES")
print(comparison.round(2))

# Step 10: Determine whether higher-priced restaurants
# are more likely to offer these services
if len(comparison) >= 2:
    first_price = comparison.index.min()
    last_price = comparison.index.max()

    print("\nHIGHER PRICE RANGE ANALYSIS")

    if (
        comparison.loc[last_price, "Online Delivery (%)"]
        > comparison.loc[first_price, "Online Delivery (%)"]
    ):
        print("Higher-priced restaurants are more likely to offer online delivery.")
    else:
        print("Higher-priced restaurants are not more likely to offer online delivery.")

    if (
        comparison.loc[last_price, "Table Booking (%)"]
        > comparison.loc[first_price, "Table Booking (%)"]
    ):
        print("Higher-priced restaurants are more likely to offer table booking.")
    else:
        print("Higher-priced restaurants are not more likely to offer table booking.")

# Step 11: Plot online delivery and table booking
comparison.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Price Range vs Online Delivery and Table Booking")
plt.xlabel("Price Range")
plt.ylabel("Availability Percentage (%)")
plt.xticks(rotation=0)
plt.legend()
plt.grid(axis="y")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "price_range_services.png")
)
plt.show()

# Step 12: Online delivery chart
plt.figure(figsize=(8, 5))

plt.bar(
    online_percentage.index.astype(str),
    online_percentage.values
)

plt.title("Online Delivery Availability by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Online Delivery (%)")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "online_delivery.png")
)
plt.show()

# Step 13: Table booking chart
plt.figure(figsize=(8, 5))

plt.bar(
    table_booking.index.astype(str),
    table_booking.values
)

plt.title("Table Booking Availability by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Table Booking (%)")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "table_booking.png")
)
plt.show()

# Step 14: Save analysis results
comparison.to_csv(
    os.path.join(output_folder, "price_range_analysis.csv")
)

print("\nLEVEL 3 - TASK 3 SUMMARY")
print("Total Restaurants Analyzed:", len(df))
print("\n", comparison.round(2))

print("\nPrice Range Analysis Completed Successfully!")

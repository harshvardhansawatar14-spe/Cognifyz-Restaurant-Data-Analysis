
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Project Title
print("=" * 60)
print("COGNIFYZ DATA SCIENCE INTERNSHIP")
print("RESTAURANT DATA ANALYSIS")
print("=" * 60)


# Load Dataset
df = pd.read_csv("Dataset (1).csv")

# Display Dataset Information
print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. COLUMN NAMES")
print(df.columns.tolist())

print("\n3. FIRST FIVE RECORDS")
print(df.head())

print("\n4. DATASET INFORMATION")
df.info()

print("\n5. MISSING VALUES")
print(df.isnull().sum())

print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\n7. NUMERICAL SUMMARY")
print(df.describe())

print("\nDATA EXPLORATION COMPLETED!")


# Handle Missing Values
df["Cuisines"] = df["Cuisines"].fillna("Unknown")

print("\n8. MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nMISSING VALUES HANDLED SUCCESSFULLY!")

# Descriptive Analysis

print("\n9. TOP 10 CITIES WITH MOST RESTAURANTS")
print(df["City"].value_counts().head(10))

print("\n10. TOP 10 MOST COMMON CUISINES")
print(df["Cuisines"].value_counts().head(10))

print("\n11. AVERAGE RESTAURANT RATING")
print(df["Aggregate rating"].mean())

print("\n12. RESTAURANTS WITH ONLINE DELIVERY")
print(df["Has Online delivery"].value_counts())

print("\nDESCRIPTIVE ANALYSIS COMPLETED!")

# Geospatial Analysis

print("\n13. GEOGRAPHIC ANALYSIS")

print("\nTop 10 Cities by Restaurant Count:")
city_counts = df["City"].value_counts().head(10)
print(city_counts)

print("\nLatitude Summary:")
print(df["Latitude"].describe())

print("\nLongitude Summary:")
print(df["Longitude"].describe())

# Create Geographic Scatter Plot
plt.figure(figsize=(10, 6))

plt.scatter(
    df["Longitude"],
    df["Latitude"],
    alpha=0.3
)

plt.title("Restaurant Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.savefig("restaurant_locations.png")
plt.show()

print("\nGEOSPATIAL ANALYSIS COMPLETED!")


# Level 2 - Table Booking and Online Delivery Analysis

print("\n14. TABLE BOOKING ANALYSIS")
print(df["Has Table booking"].value_counts())

print("\n15. ONLINE DELIVERY ANALYSIS")
print(df["Has Online delivery"].value_counts())

print("\n16. AVERAGE RATING BY TABLE BOOKING")
print(
    df.groupby("Has Table booking")["Aggregate rating"].mean()
)

print("\nTABLE BOOKING AND ONLINE DELIVERY ANALYSIS COMPLETED!")


# LEVEL 2 - TASK 1
# Table Booking and Online Delivery Analysis

print("\n" + "=" * 60)
print("LEVEL 2 - TABLE BOOKING AND ONLINE DELIVERY")
print("=" * 60)

print("\n1. TABLE BOOKING COUNT")
print(df["Has Table booking"].value_counts())

print("\n2. ONLINE DELIVERY COUNT")
print(df["Has Online delivery"].value_counts())

print("\n3. AVERAGE RATING BY TABLE BOOKING")
print(df.groupby("Has Table booking")["Aggregate rating"].mean())

print("\n4. AVERAGE RATING BY ONLINE DELIVERY")
print(df.groupby("Has Online delivery")["Aggregate rating"].mean())

print("\nTABLE BOOKING AND ONLINE DELIVERY ANALYSIS COMPLETED!")


# LEVEL 2 - TASK 2
# Price Range Analysis

print("\n" + "=" * 60)
print("PRICE RANGE ANALYSIS")
print("=" * 60)

print("\n1. RESTAURANTS BY PRICE RANGE")
print(df["Price range"].value_counts().sort_index())

print("\n2. AVERAGE RATING BY PRICE RANGE")
print(df.groupby("Price range")["Aggregate rating"].mean())

print("\n3. AVERAGE COST BY PRICE RANGE")
print(df.groupby("Price range")["Average Cost for two"].mean())

# Price Range Chart
plt.figure(figsize=(8, 5))

df["Price range"].value_counts().sort_index().plot(
    kind="bar",
    title="Restaurants by Price Range"
)

plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.tight_layout()

plt.savefig("price_range_analysis.png")
plt.show()

print("\nPRICE RANGE ANALYSIS COMPLETED!")



# LEVEL 2 - TASK 3
# Feature Engineering

print("\n" + "=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# Create Rating Category
df["Rating Category"] = pd.cut(
    df["Aggregate rating"],
    bins=[-1, 2, 3, 4, 5],
    labels=["Low", "Average", "Good", "Excellent"]
)

# Create Cost Category
df["Cost Category"] = pd.cut(
    df["Average Cost for two"],
    bins=[-1, 500, 1500, float("inf")],
    labels=["Low Cost", "Medium Cost", "High Cost"]
)

print("\n1. RATING CATEGORY")
print(df["Rating Category"].value_counts())

print("\n2. COST CATEGORY")
print(df["Cost Category"].value_counts())

print("\n3. UPDATED DATASET")
print(df.head())

print("\nFEATURE ENGINEERING COMPLETED!")



# LEVEL 1 & LEVEL 2 - DATA VISUALIZATION

print("\n" + "=" * 60)
print("DATA VISUALIZATION")
print("=" * 60)

# 1. Top 10 Cities
plt.figure(figsize=(12, 6))
top_cities = df["City"].value_counts().head(10)
sns.barplot(x=top_cities.values, y=top_cities.index)
plt.title("Top 10 Cities by Restaurant Count")
plt.xlabel("Number of Restaurants")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("top_10_cities.png")
plt.show()

# 2. Average Rating by Price Range
plt.figure(figsize=(8, 5))
rating_by_price = df.groupby("Price range", observed=False)["Aggregate rating"].mean()
sns.barplot(x=rating_by_price.index, y=rating_by_price.values)
plt.title("Average Rating by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.savefig("rating_by_price_range.png")
plt.show()

# 3. Online Delivery Analysis
plt.figure(figsize=(7, 5))
delivery_count = df["Has Online delivery"].value_counts()
plt.pie(delivery_count.values, labels=delivery_count.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Online Delivery vs No Online Delivery")
plt.tight_layout()
plt.savefig("online_delivery_analysis.png")
plt.show()

print("\nALL GRAPHS CREATED SUCCESSFULLY!")

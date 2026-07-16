import pandas as pd

# Load dataset
df = pd.read_csv("restaurant_data.csv", encoding="latin1")

# Remove missing values
df = df.dropna()

print(df.head())

# User preferences
cuisine = input("Enter Cuisine: ")
price = input("Enter Price Range (1-4): ")

# Filter restaurants
recommendations = df[
    (df['Cuisines'].str.contains(cuisine, case=False)) &
    (df['Price range'] == int(price))
]

# Display results
if len(recommendations) > 0:
    print("\nRecommended Restaurants:\n")
    print(recommendations[['Restaurant Name','Cuisines','Aggregate rating']].head(10))
else:
    print("No restaurants found.")
import pandas as pd

df = pd.read_csv("cleaned_books_data.csv")

print("FINAL EDA REPORT")

print("\nTotal Books:", len(df))
print("Total Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nAverage Price:", round(df["Price"].mean(), 2))
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())

print("\nAverage Rating:", round(df["Rating"].mean(), 2))

print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nAvailability:")
print(df["Availability"].value_counts())

print("\nEDA REPORT COMPLETED!")
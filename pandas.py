"""
Lecture: Introduction to Pandas for Data Analysis


"""

# =====================================================
# 1. Importing Pandas
# =====================================================

# Pandas is imported using the alias 'pd' (standard convention)
import pandas as pd

print("Pandas imported successfully")

# =====================================================
# 2. What is Pandas?
# =====================================================

# Pandas is used for data manipulation and analysis
# It works efficiently with tabular (row-column) data
print("Pandas is used for data manipulation and analysis")

# =====================================================
# 3. Loading Data from CSV (Syntax Demonstration)
# =====================================================

# pd.read_csv() reads a CSV file and converts it into a DataFrame
# Uncomment and use when an actual CSV file is available

# df_csv = pd.read_csv("your_file.csv")
# print(df_csv.head())   # head() shows first 5 rows of data

print("Use pd.read_csv('file.csv') to load CSV files")

# =====================================================
# 4. Pandas Series
# =====================================================

# A Series is a one-dimensional labeled array
# It can store integers, floats, strings, etc.

data = [10, 20, 30, 40, 50]

# Creating a Series from a Python list
s = pd.Series(data)

print("\nPandas Series:")
print(s)

# =====================================================
# 5. Accessing Elements in a Series
# =====================================================

# Accessing data using index label
print("\nAccess element using label s[2]:", s[2])

# iloc[] is used to access elements by integer position
print("Access element using position s.iloc[3]:", s.iloc[3])

# Slicing a Series (returns multiple values)
print("Access multiple elements s[1:4]:")
print(s[1:4])

# =====================================================
# 6. Series Attributes & Methods
# =====================================================

# values → returns data as NumPy array
print("\nSeries values:", s.values)


# shape → returns dimensions of Series
print("Series shape:", s.shape)

# size → returns number of elements
print("Series size:", s.size)

# mean(), sum(), min(), max() → statistical operations
print("Mean:", s.mean())
print("Sum:", s.sum())
print("Minimum:", s.min())
print("Maximum:", s.max())

# unique() → returns unique values
print("Unique values:", s.unique())

# nunique() → number of unique values
print("Number of unique values:", s.nunique())

# sort_values() → sorts Series values
print("\nSorted Series:")
print(s.sort_values())

# =====================================================
# 7. Pandas DataFrame
# =====================================================

# A DataFrame is a two-dimensional table (rows & columns)

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'San Francisco', 'Los Angeles', 'Chicago']
}

# Creating DataFrame from dictionary
df = pd.DataFrame(data)

print("\nPandas DataFrame:")
print(df)

# =====================================================
# 8. Column Selection
# =====================================================

# Selecting a single column (returns a Series)
print("\nSingle column - Name:")
print(df['Name'])

# Selecting multiple columns (returns a DataFrame)
print("\nMultiple columns - Name and Age:")
print(df[['Name', 'Age']])

# =====================================================
# 9. Accessing Rows
# =====================================================

# iloc[] → access rows by integer position
print("\nAccess row by position (iloc[2]):")
print(df.iloc[2])

# loc[] → access rows by index label
print("\nAccess row by label (loc[1]):")
print(df.loc[1])

# =====================================================
# 10. Slicing DataFrames
# =====================================================

# Slicing rows from index 1 to 2 (end index excluded)
print("\nSlice rows df[1:3]:")
print(df[1:3])

# =====================================================
# 11. Finding Unique Elements
# =====================================================

# unique() → finds unique values in a column
unique_ages = df['Age'].unique()
print("\nUnique ages:", unique_ages)

# =====================================================
# 12. Conditional Filtering
# =====================================================

# Filtering rows based on a condition
# Select rows where Age > 25
age_above_25 = df[df['Age'] > 25]

print("\nPeople with Age > 25:")
print(age_above_25)

# =====================================================
# 13. Saving DataFrame to CSV
# =====================================================

# to_csv() → saves DataFrame to a CSV file
# index=False prevents writing row numbers

df.to_csv("student_data.csv", index=False)
print("\nDataFrame saved as student_data.csv")

# =====================================================
# 14. DataFrame Attributes & Methods
# =====================================================

# shape → returns (rows, columns)
print("\nDataFrame shape:", df.shape)

# info() → gives data types & non-null count
print("\nDataFrame info:")
df.info()

# describe() → summary statistics for numeric columns
print("\nStatistical summary:")
print(df.describe())

# head() → first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# tail() → last 5 rows
print("\nLast 5 rows:")
print(df.tail())

# =====================================================
# 15. Sorting & Grouping
# =====================================================

# sort_values() → sort DataFrame by column
print("\nSorted by Age:")
print(df.sort_values(by='Age'))

# groupby() → groups data for aggregation
print("\nGroup by City (count):")
print(df.groupby('City').count())

# =====================================================
# 16. Handling Missing Values
# =====================================================

# Creating a copy of DataFrame
df_missing = df.copy()

# Introducing a missing value (NaN)
df_missing.loc[1, 'Age'] = None

print("\nDataFrame with missing value:")
print(df_missing)

# fillna() → fills missing values
print("\nAfter filling missing values with mean:")
print(df_missing.fillna(df_missing['Age'].mean()))

# =====================================================
# 17. Apply Function
# =====================================================

# apply() → applies a function to each element
# Adding 5 years to Age column

df['Age_plus_5'] = df['Age'].apply(lambda x: x + 5)

print("\nDataFrame after applying function:")
print(df)

# =====================================================
# End of Lecture
# =====================================================

print("\n✅ END OF PANDAS INTRODUCTION LECTURE")

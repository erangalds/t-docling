import pandas as pd

# Replace 'path/to/your/multimodal_pages.parquet' with the actual path
parquet_file_path = 'output-example-5/multimodal_2025-07-10_005421.parquet'

try:
    # Read the Parquet file into a Pandas DataFrame
    df = pd.read_parquet(parquet_file_path)

    print("Parquet file loaded successfully! Here's a glimpse of the data:")

    # Display the first few rows of the DataFrame
    print("\n--- Head of the DataFrame ---")
    print(df.head())

    # Display the columns and their data types
    print("\n--- DataFrame Info (Columns and Data Types) ---")
    df.info()

    # Display the schema (columns)
    print("\n--- DataFrame Columns ---")
    print(df.columns.tolist())

    # Get basic statistics for numerical columns
    print("\n--- DataFrame Description (Statistical Summary) ---")
    print(df.describe())

    # Access specific columns (e.g., if there's a 'text' or 'page_num' column)
    # print("\n--- Sample Text Column ---")
    # if 'text' in df.columns:
    #     print(df['text'].sample(5)) # Print 5 random text entries

    # print("\n--- Unique Page Numbers ---")
    # if 'page_num' in df.columns:
    #     print(df['page_num'].unique())

except FileNotFoundError:
    print(f"Error: The file '{parquet_file_path}' was not found. Please check the path.")
except Exception as e:
    print(f"An error occurred: {e}")
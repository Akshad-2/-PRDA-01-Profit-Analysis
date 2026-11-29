
import os
from pathlib import Path

import pandas as pd
import mysql.connector
from dotenv import load_dotenv

# Locate the main project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Load database credentials from .env
load_dotenv(PROJECT_DIR / ".env")

connection = None
cursor = None

try:
    # Read database settings
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connection_timeout=15
    )

    print("Database connected successfully!")

    cursor = connection.cursor()

    # Extract all records from startup table
    cursor.execute("SELECT * FROM startup")

    rows = cursor.fetchall()

    # Get actual column names from database
    columns = [item[0] for item in cursor.description]

    # Convert database results into DataFrame
    df = pd.DataFrame(rows, columns=columns)

    # Check whether data was retrieved
    if df.empty:
        raise ValueError("No records found in startup table.")

    # Create output directory
    output_folder = PROJECT_DIR / "data" / "raw"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Save extracted dataset
    output_file = output_folder / "startup.csv"

    df.to_csv(output_file, index=False)

    print("\nDATA EXTRACTION COMPLETED")
    print("-------------------------")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))
    print("Columns:", list(df.columns))
    print("\nFirst five records:")
    print(df.head())

    print("\nCSV saved successfully at:")
    print(output_file)

except (mysql.connector.Error, ValueError) as error:
    print("Data extraction failed:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    print("\nDatabase connection closed.")




import os
import mysql.connector
from dotenv import load_dotenv

# Load credentials from the .env file
load_dotenv()

try:
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connection_timeout=15
    )

    if connection.is_connected():
        print("Database connection successful!")

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")
        print("Connected database:", cursor.fetchone()[0])

        cursor.execute("SHOW TABLES")
        print("\nAvailable tables:")

        for table in cursor.fetchall():
            print(table[0])

        cursor.execute("SELECT COUNT(*) FROM startup")
        count = cursor.fetchone()[0]

        print("\nTotal startup records:", count)

        cursor.close()
        connection.close()

except mysql.connector.Error as error:
    print("Database connection failed.")
    print("Error:", error)

except (TypeError, ValueError):
    print("Please check your .env configuration.")


import pandas as pd
import pymysql
from getpass import getpass

# MySQL connection
password = getpass("Enter MySQL password: ")

connection = pymysql.connect(
    host="localhost",
    user="root",
    password=password,
    database="ecommerce_analytics",
    port=3306
)

cursor = connection.cursor()

file_path = "dataset/cleaned_retail.csv"

total_rows = 0

try:
    for chunk in pd.read_csv(file_path, chunksize=5000):

        data = [
            tuple(None if pd.isna(value) else value for value in row)
            for row in chunk.itertuples(index=False, name=None)
        ]

        query = """
        INSERT INTO retail_transactions
        (InvoiceNo, StockCode, Description, Quantity,
         InvoiceDate, UnitPrice, CustomerID, Country, Revenue)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.executemany(query, data)
        connection.commit()

        total_rows += len(data)
        print("Imported rows:", total_rows)

    print("All data imported successfully!")

except Exception as error:
    connection.rollback()
    print("Import error:", error)

finally:
    cursor.close()
    connection.close()

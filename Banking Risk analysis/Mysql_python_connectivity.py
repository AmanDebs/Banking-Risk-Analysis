import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Aman@2003",
        database="Banking_case"
    )
    if conn.is_connected():
        print("Connected to MySQL database successfully!")
    else:
        print("Failed to connect to MySQL database.")

except mysql.connector.Error as err:
    print(f"Error: {err}")

import pandas as pd

query = "Select * from Banking_case.Customer"

df = pd.read_sql(query,conn)
conn.close()
print(df.head(5))
print(df.info())
import sqlite3
import pandas as p

conn = sqlite3.connect('database.db')

print("\n",p.read_sql_query("""SELECT * FROM sqlite_master where type = 'table';""",conn))

print("\n",p.read_sql_query("""SELECT * FROM Customers;""",conn))
print("\n",p.read_sql_query("""SELECT * FROM Salesmans;""",conn))
print("\n",p.read_sql_query("""SELECT * FROM Orders;""",conn))
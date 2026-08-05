import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('CREATE TABLE emr (patient_name TEXT(100), date_of_birth DATE, address TEXT(100));')
conn.commit()


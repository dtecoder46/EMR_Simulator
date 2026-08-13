import sqlite3
from faker import Faker

fake = Faker()

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('CREATE TABLE emr (first_name TEXT(100), date_of_birth TEXT(10), address TEXT(100));')
conn.commit()

name = fake.name()
birth = fake.date()

print(birth)

cursor.execute(f'INSERT INTO emr VALUES (\"{name}\", \"{birth}\", \"5205 Random Way, Portland, ME 2121\");')
conn.commit()

cursor.execute('SELECT * FROM emr')

emr = cursor.fetchall()

print(emr)


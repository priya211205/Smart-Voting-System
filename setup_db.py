import sqlite3
import re

# Create SQLite database and tables
conn = sqlite3.connect('evote.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS admin (uname TEXT, password TEXT)''')
c.execute('''INSERT INTO admin VALUES ('admin', 'admin')''')

c.execute('''CREATE TABLE IF NOT EXISTS candidate (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, area TEXT, pname TEXT, image TEXT, col6 TEXT, col7 TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS edate (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, date TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS officer (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, fname TEXT, gender TEXT, address TEXT, city TEXT, state TEXT, pnumber TEXT, uname TEXT, password TEXT, email TEXT, ptype TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS register (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, fname TEXT, gender TEXT, address TEXT, city TEXT, state TEXT, pnumber TEXT, anumber TEXT, uname TEXT, email TEXT, col12 TEXT, col13 TEXT, col14 TEXT, status TEXT, col16 TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS result (id INTEGER PRIMARY KEY AUTOINCREMENT, uid TEXT, cid TEXT, count TEXT, hash TEXT)''')

conn.commit()
conn.close()

# Modify app.py to use SQLite
with open('app.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace mysql.connector import with sqlite3
code = code.replace('import mysql.connector', 'import sqlite3')

# Replace MySQL connections
conn_str = "conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')"
sqlite_str = "conn = sqlite3.connect('evote.db', check_same_thread=False)"
code = code.replace(conn_str, sqlite_str)

# Fix insert statements replacing '' with NULL for the first auto-increment ID
code = code.replace("values('','", "values(NULL,'")
code = code.replace("value('','", "values(NULL,'")  # SQLite uses VALUES not VALUE
code = code.replace("VALUES ('','", "VALUES (NULL,'")

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Database and app.py updated successfully.")

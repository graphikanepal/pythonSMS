import sqlite3 

con = sqlite3.connect("database.db")

data = con.execute("SELECT * FROM users").fetchall()

for user in data:
    print(data)

con.close()
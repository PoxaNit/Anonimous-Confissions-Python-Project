import sqlite3

con = sqlite3.connect("../database.db")

cur = con.cursor()

cur.execute("""

 CREATE TABLE IF NOT EXISTS posts (
   id      INTEGER PRIMARY KEY AUTOINCREMENT,
   title   TEXT,
   content TEXT
 );

""")

con.close()

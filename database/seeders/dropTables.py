import sqlite3

con = sqlite3.connect("../database.db")

cur = con.cursor()

cur.execute("""

    SELECT tbl_name from sqlite_schema
    WHERE tbl_name != 'sqlite_sequence';

""")

tables = cur.fetchall()

for tbl in tables:

    cur.execute(f"""

        DROP TABLE {tbl[0]};

    """)

con.close()

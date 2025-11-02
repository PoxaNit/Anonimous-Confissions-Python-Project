import sqlite3

con = sqlite3.connect("../database.db")

cur = con.cursor()

cur.execute("""

    SELECT tbl_name FROM sqlite_schema
    WHERE tbl_name != 'sqlite_sequence';

""")

tables = cur.fetchall()

for tbl in tables:
    cur.execute(f"""

      DELETE FROM {tbl[0]};

    """)

con.commit()

con.close()

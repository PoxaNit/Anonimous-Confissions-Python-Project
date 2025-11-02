import sqlite3
from pathlib import Path

con = sqlite3.connect("../database.db")

cur = con.cursor()

files = []

for path in Path(".").glob("data/posts/*"):

    file    = open(path)
    content = file.read()

    file.close()

    cur.execute(f"""

      INSERT INTO posts (
        title,
        content
      )

      VALUES (
        "TESTING...",
        "{content}"
      );

    """)

con.commit()

con.close()

import sqlite3
from pathlib import Path
from config.paths import BASE_DIR


db = sqlite3.connect(BASE_DIR / "company.db")

cursor = db.cursor()

with open(BASE_DIR / "schema.sql") as f:
    cursor.executescript(f.read())

employees = [

    ("Alice", "HR", 50000),

    ("Bob", "Sales", 62000),

    ("Charlie", "Engineering", 85000),

    ("David", "Engineering", 90000),

    ("Eva", "Sales", 70000)

]

cursor.executemany(

    """
    INSERT INTO employees
    (name,department,salary)
    VALUES (?,?,?)
    """,

    employees

)

db.commit()

db.close()

print("Database created.")
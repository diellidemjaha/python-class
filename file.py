import sqlite3

with sqlite3.connect("company.db") as connection:
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """)

    cursor.execute(
        "INSERT INTO projects(title) VALUES(?)",
        ("AI Development",)
    )


    cursor.execute("SELECT * FROM projects")

    projects = cursor.fetchall()

    for project in projects:
        print(project)
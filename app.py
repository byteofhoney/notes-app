import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="myapp"
)

cursor = connection.cursor()

title = input("Enter note title: ")
body = input("Enter note body: ")

cursor.execute("INSERT INTO notes (title, body) VALUES (%s, %s)", (title, body))
connection.commit()

print("\nAll your notes:")
cursor.execute("SELECT * FROM notes")
notes = cursor.fetchall()

for note in notes:
    print(note)

connection.close()
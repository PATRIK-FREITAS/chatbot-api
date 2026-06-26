import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM conversas")
rows = cursor.fetchall()

print("Conversas salvas no banco:\n")

for row in rows:
    print(row)

conn.close()
import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(conversas);")
columns = cursor.fetchall()

print("Estrutura da tabela conversas:")

for col in columns:
    print(col)

conn.close()
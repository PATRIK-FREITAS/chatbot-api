import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO conversas (telefone, pergunta, resposta)
VALUES (?, ?, ?)
""", ("55999999999", "Oi chatbot", "Olá! Estou funcionando!"))

conn.commit()
conn.close()

print("Conversa salva com sucesso!")
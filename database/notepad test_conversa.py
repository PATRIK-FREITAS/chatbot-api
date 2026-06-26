import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO conversas (telefone, pergunta, resposta)
VALUES (?, ?, ?)
""", ("55999999999", "Oi", "Olá! Como posso te ajudar?"))

conn.commit()
conn.close()

print("Conversa salva com sucesso!")
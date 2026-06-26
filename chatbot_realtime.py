

import sqlite3

conn = sqlite3.connect("database/chatbot.db")
cursor = conn.cursor()

TELEFONE_FIXO = "55999999999"

print("🤖 Bot inteligente iniciado! Digite 'sair' para encerrar.\n")

def responder(pergunta):
    msg = pergunta.lower()

    # 🟢 Saudação
    if "oi" in msg or "olá" in msg or "bom dia" in msg:
        return "Olá! 👋 Como posso te ajudar hoje?"

    # 🟡 Ajuda
    elif "ajuda" in msg or "suporte" in msg:
        return "Posso te ajudar com: preços, informações ou suporte técnico."

    # 💰 Preço
    elif "preço" in msg or "valor" in msg:
        return "Nossos planos começam a partir de R$ 19,90."

    # 📦 Produto
    elif "produto" in msg:
        return "Temos soluções de chatbot e automação para empresas."

    # ❓ padrão
    else:
        return "Não entendi bem 🤔, pode reformular?"

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        print("🤖 Bot encerrado.")
        break

    resposta = responder(pergunta)

    cursor.execute("""
        INSERT INTO conversas (telefone, pergunta, resposta)
        VALUES (?, ?, ?)
    """, (TELEFONE_FIXO, pergunta, resposta))

    conn.commit()

    print("Bot:", resposta)
    print("-" * 40)

conn.close()
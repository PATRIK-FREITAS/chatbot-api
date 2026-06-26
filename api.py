from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

# ----------------------------
# BANCO DE DADOS
# ----------------------------
os.makedirs("database", exist_ok=True)

def init_db():
    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telefone TEXT,
            pergunta TEXT,
            resposta TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ----------------------------
# CHATBOT INTELIGENTE
# ----------------------------
def responder(mensagem):
    msg = mensagem.lower()

    if "oi" in msg or "olá" in msg:
        return "Olá! 👋 Sou da PatSolutions. Como posso te ajudar?"

    if "serviço" in msg or "servicos" in msg:
        return "Oferecemos: Sites, Sistemas Web, Automação e IA."

    if "orçamento" in msg or "preço" in msg or "valor" in msg:
        return "Me diga o que você precisa que te passo um orçamento personalizado."

    if "suporte" in msg:
        return "Nosso suporte está disponível para clientes ativos."

    return "Posso te ajudar com serviços, orçamento ou suporte. 😊"

# ----------------------------
# SALVAR NO BANCO
# ----------------------------
def salvar(telefone, pergunta, resposta):
    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO conversas (telefone, pergunta, resposta)
        VALUES (?, ?, ?)
    """, (telefone, pergunta, resposta))

    conn.commit()
    conn.close()

# ----------------------------
# ROTAS
# ----------------------------
@app.route("/")
def home():
    return "API do chatbot rodando 🚀"

@app.route("/mensagem", methods=["POST"])
def mensagem():
    data = request.json

    telefone = data.get("telefone", "desconhecido")
    pergunta = data.get("mensagem", "")

    resposta = responder(pergunta)

    salvar(telefone, pergunta, resposta)

    return jsonify({
        "resposta": resposta
    })

@app.route("/conversas")
def conversas():
    conn = sqlite3.connect("database/chatbot.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM conversas")
    dados = cursor.fetchall()

    conn.close()

    return jsonify(dados)
import os

# ----------------------------
# START SERVER
# ----------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
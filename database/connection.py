import sqlite3

DATABASE = "chatbot.db"

def conectar():
    return sqlite3.connect(DATABASE)
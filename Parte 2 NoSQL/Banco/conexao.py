import os
from pymongo import MongoClient, ReturnDocument
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

MONGO_HOST = os.getenv("MONGO_HOST")
MONGO_PORT = int(os.getenv("MONGO_PORT"))
MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASSWORD = os.getenv("MONGO_PASSWORD")
MONGO_DATABASE = os.getenv("MONGO_DATABASE")

cliente = MongoClient(
    host=MONGO_HOST,
    port=MONGO_PORT,
    username=MONGO_USER,
    password=MONGO_PASSWORD,
    authSource="admin"
)

banco = cliente[MONGO_DATABASE]

def testar_conexao():
    try:
        cliente.admin.command("ping")
        print("Conexão com o MongoDB estabelecida com sucesso!")
        return True
    except Exception as erro:
        print(f"Erro ao conectar ao MongoDB: {erro}")
        return False
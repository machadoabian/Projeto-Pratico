import os
from pymongo import MongoClient, ReturnDocument
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DATABASE = os.getenv("MONGO_DATABASE")

cliente = MongoClient(MONGO_URI)

banco = cliente[MONGO_DATABASE]

def testar_conexao():
    try:
        cliente.admin.command("ping")
        print("Conexão com o MongoDB estabelecida com sucesso!")
        return True
    except Exception as erro:
        print(f"Erro ao conectar ao MongoDB: {erro}")
        return False
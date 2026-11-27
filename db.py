import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def conectar():
    return psycopg2.connect(host=os.getenv("DB_HOST"), port=5432,
                            dbname=os.getenv("DB_NAME"),
                            user=os.getenv("DB_USER"),
                            password=os.getenv("DB_PASS"))

def executar(comando, params=None, buscar=False):
    """Roda o comando. buscar=True devolve as linhas; senão, quantas linhas mudaram.
    Em caso de erro, desfaz e devolve None."""
    con = conectar()
    try:
        with con.cursor() as cur:
            cur.execute(comando, params)
            resultado = cur.fetchall() if buscar else cur.rowcount
        con.commit()
        return resultado
    except psycopg2.Error as e:
        con.rollback()
        print("Erro do banco:", e.pgerror or e)
        return None
    finally:
        con.close()
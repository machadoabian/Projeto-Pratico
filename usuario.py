from psycopg2 import sql
from db import executar

CAMPOS = ["nome", "data_nascimento", "email", "telefone", "login", "senha"]

def buscar_usuario(cpf):
    return executar("""SELECT cpf::text, nome, data_nascimento, email, telefone, login
                       FROM universidade.usuario WHERE cpf = %s""", (cpf,), buscar=True)

def listar_usuarios():
    linhas = executar("""SELECT cpf::text, nome, data_nascimento, email, telefone, login
                         FROM universidade.usuario ORDER BY nome""", buscar=True)
    for l in linhas or []:
        print(l)

def inserir_usuario(cpf, nome, nasc, emails, telefones, login, senha):
    n = executar("INSERT INTO universidade.usuario VALUES (%s,%s,%s,%s,%s,%s,%s)",
                 (cpf, nome, nasc, emails, telefones, login, senha))
    if n:
        print("Inserido:", buscar_usuario(cpf))

def atualizar_usuario(cpf, campo, valor):
    if campo not in CAMPOS:
        print("Campo inválido. Opções:", CAMPOS)
        return
    print("Antes:", buscar_usuario(cpf))
    comando = sql.SQL("UPDATE universidade.usuario SET {} = %s WHERE cpf = %s").format(sql.Identifier(campo))
    n = executar(comando, (valor, cpf))
    if n == 0:
        print("Nenhum usuário com esse CPF.")
    elif n:
        print("Depois:", buscar_usuario(cpf))

def excluir_usuario(cpf):
    # guarda a matrícula ANTES, para mostrar o SET NULL depois
    prof = executar("SELECT mat_professor FROM universidade.professor WHERE cpf = %s", (cpf,), buscar=True)
    n = executar("DELETE FROM universidade.usuario WHERE cpf = %s", (cpf,))
    if n == 0:
        print("Nenhum usuário com esse CPF.")
    elif n:
        print("Usuário excluído.")
        if prof:
            mat = prof[0][0]
            print("Professor depois (cpf virou NULL):",
                  executar("SELECT * FROM universidade.professor WHERE mat_professor = %s", (mat,), buscar=True))
from Banco.conexao import banco
from pymongo.errors import DuplicateKeyError

def criar_usuario(cpf, nome, data_nascimento=None, email=None, telefone=None, login=None, senha=None):
    try:
        usuario = {
            "cpf": str(cpf),
            "nome": nome,
            "data_nascimento": data_nascimento,
            "email": email if email is not None else [],
            "telefone": telefone if telefone is not None else [],
            "login": login,
            "senha": senha
        }

        banco["usuario"].insert_one(usuario)
        print(f"Usuário {nome} criado com sucesso.")
        return True
    except DuplicateKeyError:
        print(f"Erro: CPF ou login já cadastrado.")
        return False
    except Exception as erro:
        print(f"Erro ao criar usuário: {erro}")
        return False

def listar_usuarios():
    usuarios = list(banco["usuario"].find())
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
    else:
        for usuario in usuarios:
            print(usuario)

def atualizar_usuario(cpf, novos_dados):
    if "cpf" in novos_dados:
        print("Erro: não é permitido alterar o CPF.")
        return False

    resultado = banco["usuario"].update_one({"cpf": str(cpf)}, {"$set": novos_dados})
    if resultado.matched_count > 0:
        if resultado.modified_count > 0:
            print("Usuário atualizado com sucesso.")
        else:
            print("Nenhum dado foi alterado.")
    else:
        print("Usuário não encontrado.")

    return resultado.matched_count > 0

#Tanto estudante.cpf quanto professor.cpf possuem uma chave estrangeira para usuario.cpf com ON DELETE SET NULL.
#Isso significa que, ao excluir um usuário, os CPFs associados a ele nessas duas coleções devem ser definidos como None antes da exclusão.
def deletar_usuario(cpf):
    cpf = str(cpf)

    banco["estudante"].update_many({"cpf": cpf}, {"$set": {"cpf": None}})

    banco["professor"].update_many({"cpf": cpf}, {"$set": {"cpf": None}})

    resultado = banco["usuario"].delete_one({"cpf": str(cpf)})

    if resultado.deleted_count > 0:
        print("Usuário deletado com sucesso.")
    else:
        print("Usuário não encontrado.")
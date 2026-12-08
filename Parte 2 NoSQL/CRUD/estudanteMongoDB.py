from Banco.conexao import banco
from pymongo.errors import DuplicateKeyError

def criar_estudante(mat_estudante, cpf=None, MC=None, ano_ingresso=None):
    try:
        if cpf is not None:
            if banco["usuario"].find_one({"cpf": str(cpf)}) is None:
                print("Erro: usuário não encontrado.")
                return False
            
        estudante = {
            "mat_estudante": mat_estudante,
            "cpf": str(cpf) if cpf is not None else None,
            "MC": MC,
            "ano_ingresso": ano_ingresso
        }

        banco["estudante"].insert_one(estudante)
        print(f"Estudante {mat_estudante} criado com sucesso.")
        return True
    except DuplicateKeyError:
        print(f"Erro: matrícula ou cpf já cadastrados.")
        return False
    except Exception as erro:
        print(f"Erro ao criar estudante: {erro}")
        return False

def listar_estudantes():
    estudantes = list(banco["estudante"].find())

    if len(estudantes) == 0:
        print("Nenhum estudante cadastrado.")
    else:
        for estudante in estudantes:
            print(estudante)

#Não permite alterar matrícula
#Impede que um estudante seja associado a um cpf inexistente em usuário
def atualizar_estudante(mat_estudante, novos_dados):
    if "mat_estudante" in novos_dados:
        print("Erro: não é permitido alterar a matrícula.")
        return False

    if "cpf" in novos_dados and novos_dados["cpf"] is not None:
        cpf = str(novos_dados["cpf"])

        usuario = banco["usuario"].find_one({"cpf": cpf})

        if usuario is None:
            print("Erro: usuário não encontrado.")
            return False

        novos_dados["cpf"] = cpf

    resultado = banco["estudante"].update_one({"mat_estudante": mat_estudante}, {"$set": novos_dados})

    if resultado.matched_count > 0:
        if resultado.modified_count > 0:
            print("Estudante atualizado com sucesso.")
        else:
            print("Nenhum dado foi alterado.")
    else:
        print("Estudante não encontrado.")

    return resultado.matched_count > 0

#A tabela vinculo possui uma chave estrangeira para estudante.mat_estudante com ON DELETE SET NULL
#Portanto, quando um estudante é excluído, os vínculos associados a ele devem permanecer no banco, mas com mat_estudante = None
def deletar_estudante(mat_estudante):
    banco["vinculo"].update_many({"mat_estudante": mat_estudante}, {"$set": {"mat_estudante": None}})

    resultado = banco["estudante"].delete_one({"mat_estudante": mat_estudante})

    if resultado.deleted_count > 0:
        print("Estudante deletado com sucesso.")
    else:
        print("Estudante não encontrado.")
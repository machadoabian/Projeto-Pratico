from Banco.conexao import banco
from pymongo import ReturnDocument
from pymongo.errors import DuplicateKeyError

#Gerar IDs de vínculo e curso
def gerar_id(nome_contador):
    contador = banco["contadores"].find_one_and_update({"_id": nome_contador}, {"$inc": {"sequencia": 1}}, upsert=True, return_document=ReturnDocument.AFTER)
    return contador["sequencia"]

def criar_curso(nome, turno, grau=None, campus=None, nivel=None):
    try:
        curso = {
            "idCurso": gerar_id("idCurso"),
            "nome": nome,
            "turno": turno,
            "grau": grau,
            "campus": campus,
            "nivel": nivel
        }

        banco["curso"].insert_one(curso)
        print("Curso cadastrado com sucesso.")
        return True
    except DuplicateKeyError:
        print("Erro: já existe um curso com essas características.")
        return False
    except Exception as erro:
        print(f"Erro ao cadastrar curso: {erro}")
        return False

def listar_cursos():
    cursos = list(banco["curso"].find())

    if len(cursos) == 0:
        print("Nenhum curso cadastrado.")
    else:
        for curso in cursos:
            print(curso)

#ID do curso é chave primária
def atualizar_curso(id_curso, novos_dados):
    if "idCurso" in novos_dados:
        print("Erro: não é permitido alterar o ID do curso")
        return False

    resultado = banco["curso"].update_one({"idCurso": id_curso}, {"$set": novos_dados})

    if resultado.matched_count > 0:
        if resultado.modified_count > 0:
            print("Curso atualizado com sucesso.")
        else:
            print("Nenhum dado foi alterado.")
    else:
        print("Curso não encontrado.")

    return resultado.matched_count > 0

#No esquema SQL, a coluna vinculo.curso possui uma chave estrangeira para curso.idCurso com ON DELETE SET NULL.
#Então, antes de excluir um curso,sua referência precisa ser removida dos vínculos associados.
def deletar_curso(id_curso):
    banco["vinculo"].update_many({"curso": id_curso}, {"$set": {"curso": None}})

    resultado = banco["curso"].delete_one({"idCurso": id_curso})

    if resultado.deleted_count > 0:
        print("Curso excluído com sucesso.")
    else:
        print("Curso não encontrado.")
from Banco.conexao import banco
from CRUD.cursoMongoDB import gerar_id

def criar_vinculo(mat_estudante, curso, data_entrada=None, status=None, data_saida=None):
    try:
        if banco["estudante"].find_one({"mat_estudante": mat_estudante}) is None:
            print("Erro: estudante não encontrado.")
            return False

        if banco["curso"].find_one({"idCurso": curso}) is None:
            print("Erro: curso não encontrado.")
            return False

        vinculo = {
            "idVinculo": gerar_id("idVinculo"),
            "mat_estudante": mat_estudante,
            "curso": curso,
            "data_entrada": data_entrada,
            "status": status,
            "data_saida": data_saida
        }

        banco["vinculo"].insert_one(vinculo)
        print("Vínculo cadastrado com sucesso.")
        return True
    except Exception as erro:
        print(f"Erro ao cadastrar vínculo: {erro}")
        return False

def listar_vinculos():
    vinculos = list(banco["vinculo"].find())

    if len(vinculos) == 0:
        print("Nenhum vínculo cadastrado.")
    else:
        for vinculo in vinculos:
            print(vinculo)

#Se a matrícula do estudante for alterada, o estudante informado precisa existir na coleção estudante.
#Se o curso for alterado, o curso informado precisa existir na coleção curso.
#ID do vínculo é chave primária.
def atualizar_vinculo(id_vinculo, novos_dados):
    if "idVinculo" in novos_dados:
        print("Erro: não é permitido alterar o ID do vínculo.")
        return False

    if "mat_estudante" in novos_dados and novos_dados["mat_estudante"] is not None:
        estudante = banco["estudante"].find_one({"mat_estudante": novos_dados["mat_estudante"]})

        if estudante is None:
            print("Erro: estudante não encontrado.")
            return False

    if "curso" in novos_dados and novos_dados["curso"] is not None:
        curso = banco["curso"].find_one({"idCurso": novos_dados["curso"]})

        if curso is None :
            print("Erro: curso não encontrado.")
            return False

    resultado = banco["vinculo"].update_one({"idVinculo": id_vinculo}, {"$set": novos_dados})

    if resultado.matched_count > 0:
        if resultado.modified_count > 0:
            print("Vínculo atualizado com sucesso.")
        else:
            print("Nenhum dado foi alterado.")
    else:
        print("Vínculo não encontrado.")

    return resultado.matched_count > 0

def deletar_vinculo(id_vinculo):
    resultado = banco["vinculo"].delete_one({"idVinculo": id_vinculo})

    if resultado.deleted_count > 0:
        print("Vínculo deletado com sucesso.")
    else:
        print("Vínculo não encontrado.")
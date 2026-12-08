from Banco.conexao import banco

def criar_colecoes():
    nomes = [
        "usuario",
        "professor",
        "departamento",
        "curso",
        "estudante",
        "vinculo",
        "projeto",
        "plano",
        "disciplina",
        "semestre",
        "sala",
        "horario",
        "turma",
        "leciona",
        "alocacao",
        "cursa"
    ]

    existentes = banco.list_collection_names()

    for nome in nomes:
        if nome not in existentes:
            banco.create_collection(nome)
            print(f"Coleção '{nome}' criada com sucesso")
        else:
            print(f"Coleção '{nome}' já existe")

    print("Coleções verificadas com sucesso")
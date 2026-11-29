import os
from pymongo import MongoClient, ReturnDocument
from dotenv import load_dotenv
from pymongo.errors import DuplicateKeyError
from datetime import datetime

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

def criar_indices():
    banco["usuario"].create_index("cpf", unique=True, name="pk_usuario")
    banco["usuario"].create_index("login", unique=True, name="uk_usuario_login", partialFilterExpression={"login": {"$type": "string"}})

    banco["professor"].create_index("mat_professor", unique=True, name="pk_professor")
    banco["professor"].create_index("cpf", unique=True, name="uk_professor_cpf", partialFilterExpression={"cpf": {"$type": "string"}})

    banco["departamento"].create_index("cod_depto", unique=True, name="pk_departamento")

    banco["curso"].create_index("idCurso", unique=True, name="pk_curso")
    banco["curso"].drop_index("uk_curso")
    banco["curso"].create_index([("nome", 1), ("turno", 1), ("campus", 1), ("nivel", 1)], unique=True, name="uk_curso", partialFilterExpression={"campus": {"$type": "string"}, "nivel": {"$type": "string"}})

    banco["estudante"].create_index("mat_estudante", unique=True, name="pk_estudante")
    banco["estudante"].create_index("cpf", unique=True, name="uk_estudante_cpf", partialFilterExpression={"cpf": {"$type": "string"}})

    banco["vinculo"].create_index("idVinculo", unique=True, name="pk_vinculo")

    banco["projeto"].create_index("id_projeto", unique=True, name="pk_projeto")

    banco["plano"].create_index([("mat_estudante", 1), ("ano", 1)], unique=True, name="pk_plano")

    banco["disciplina"].create_index("cod_disc", unique=True, name="pk_disciplina")

    banco["semestre"].create_index([("ano", 1), ("semestre", 1)], unique=True, name="pk_semestre")

    banco["sala"].create_index("id_sala", unique=True, name="pk_sala")

    banco["horario"].create_index("id_horario", unique=True, name="pk_horario")

    banco["turma"].create_index("id_turma", unique=True, name="pk_turma")
    banco["turma"].drop_index("uk_turma")
    banco["turma"].create_index([("cod_disc", 1), ("numero", 1), ("semestre", 1), ("ano", 1)], unique=True, name="uk_turma", partialFilterExpression={"numero": {"$type": "int"}, "semestre": {"$type": "int"}, "ano": {"$type": "int"}})
    
    banco["leciona"].create_index([("id_turma", 1), ("mat_professor", 1)], unique=True, name="pk_leciona")

    banco["alocacao"].create_index([("id_turma", 1), ("id_horario", 1)], unique=True, name="pk_alocacao")
    banco["alocacao"].drop_index("uk_alocacao_horario_sala")
    banco["alocacao"].create_index([("id_horario", 1), ("id_sala", 1)], unique=True, name="uk_alocacao_horario_sala", partialFilterExpression={"id_sala": {"$type": "int"}})

    banco["cursa"].create_index([("mat_estudante", 1), ("id_turma", 1)], unique=True, name="pk_cursa")

    print("Índices criados com sucesso")

def criar_validadores():

    validador_usuario = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cpf", "nome"],
            "properties": {
                "cpf": {
                    "bsonType": "string",
                    "maxLength": 13,
                    "description": "CPF deve ser armazenado como texto"
                },
                "nome": {
                    "bsonType": "string",
                    "maxLength": 100
                },
                "data_nascimento": {
                    "bsonType": ["date", "null"]
                },
                "email": {
                    "bsonType": "array",
                    "items": {
                        "bsonType": "string"
                    }
                },
                "telefone": {
                    "bsonType": "array",
                    "items": {
                        "bsonType": "string"
                    }
                },
                "login": {
                    "bsonType": ["string", "null"],
                    "maxLength": 45
                },
                "senha": {
                    "bsonType": ["string", "null"],
                    "maxLength": 32
                }
            }
        }
    }

    banco.command({
        "collMod": "usuario",
        "validator": validador_usuario,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção usuario criado com sucesso")

    validador_professor = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_professor"],
            "properties": {
                "mat_professor": {
                    "bsonType": "string",
                    "maxLength": 7
                },
                "cpf": {
                    "bsonType": ["string", "null"],
                    "maxLength": 13
                },
                "departamento": {
                    "bsonType": ["string", "null"],
                    "maxLength": 5
                },
                "formacao": {
                    "bsonType": ["string", "null"],
                    "enum": [
                        "Graduação",
                        "Especialização",
                        "Mestrado",
                        "Doutorado",
                        None
                    ]
                },
                "data_admissao": {
                    "bsonType": ["date", "null"]
                },
                "tipo_jornada_trabalho": {
                    "bsonType": ["string", "null"],
                    "enum": ["20h", "40h", "DE", None]
                },
                "salario": {
                    "bsonType": [
                        "double",
                        "int",
                        "long",
                        "decimal",
                        "null"
                    ]
                }
            }
        }
    }

    banco.command({
        "collMod": "professor",
        "validator": validador_professor,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção professor criado com sucesso")

    validador_departamento = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cod_depto", "nome"],
            "properties": {
                "cod_depto": {
                    "bsonType": "string",
                    "maxLength": 5
                },
                "nome": {
                    "bsonType": "string",
                    "maxLength": 50
                },
                "chefe": {
                    "bsonType": ["string", "null"],
                    "maxLength": 7
                },
                "orcamento": {
                    "bsonType": [
                        "double",
                        "int",
                        "long",
                        "decimal",
                        "null"
                    ],
                    "minimum": 0
                },
                "comissal": {
                    "bsonType": [
                        "double",
                        "int",
                        "long",
                        "decimal",
                        "null"
                    ]
                }
            }
        }
    }

    banco.command({
        "collMod": "departamento",
        "validator": validador_departamento,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção departamento criado com sucesso")

    validador_curso = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["idCurso", "nome", "turno"],
            "properties": {
                "idCurso": {
                    "bsonType": ["int", "long"]
                },
                "nome": {
                    "bsonType": "string",
                    "maxLength": 100
                },
                "grau": {
                    "bsonType": ["string", "null"],
                    "enum": [
                        "Bacharelado",
                        "Licenciatura Plena",
                        None
                    ]
                },
                "turno": {
                    "bsonType": "string",
                    "enum": [
                        "Matutino",
                        "Vespertino",
                        "Noturno",
                        "Turno Indefinido"
                    ]
                },
                "campus": {
                    "bsonType": ["string", "null"],
                    "maxLength": 100
                },
                "nivel": {
                    "bsonType": ["string", "null"],
                    "enum": [
                        "Graduação",
                        "Mestrado",
                        "Doutorado",
                        "Lato",
                        None
                    ]
                }
            }
        }
    }

    banco.command({
        "collMod": "curso",
        "validator": validador_curso,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção curso criado com sucesso")

    validador_estudante = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante"],
            "properties": {
                "mat_estudante": {
                    "bsonType": "string",
                    "maxLength": 7
                },
                "cpf": {
                    "bsonType": ["string", "null"],
                    "maxLength": 13
                },
                "MC": {
                    "bsonType": [
                        "decimal",
                        "double",
                        "int",
                        "long",
                        "null"
                    ]
                },
                "ano_ingresso": {
                    "bsonType": ["int", "long", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "estudante",
        "validator": validador_estudante,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção estudante criado com sucesso")

    validador_vinculo = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["idVinculo"],
            "properties": {
                "idVinculo": {
                    "bsonType": ["int", "long"]
                },
                "mat_estudante": {
                    "bsonType": ["string", "null"],
                    "maxLength": 7
                },
                "curso": {
                    "bsonType": ["int", "long", "null"]
                },
                "data_entrada": {
                    "bsonType": ["date", "null"]
                },
                "status": {
                    "bsonType": ["string", "null"],
                    "enum": [
                        "Ativo",
                        "Cancelada",
                        "Formando",
                        "Graduado",
                        None
                    ]
                },
                "data_saida": {
                    "bsonType": ["date", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "vinculo",
        "validator": validador_vinculo,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção vinculo criado com sucesso")

    validador_projeto = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_projeto"],
            "properties": {
                "id_projeto": {
                    "bsonType": ["int", "long"]
                },
                "descricao": {
                    "bsonType": ["string", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "projeto",
        "validator": validador_projeto,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção projeto criado com sucesso")

    validador_plano = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante", "ano"],
            "properties": {
                "id_projeto": {
                    "bsonType": ["int", "long", "null"]
                },
                "mat_professor": {
                    "bsonType": ["string", "null"],
                    "maxLength": 7
                },
                "mat_estudante": {
                    "bsonType": "string",
                    "maxLength": 7
                },
                "ano": {
                    "bsonType": ["int", "long"]
                }
            }
        }
    }

    banco.command({
        "collMod": "plano",
        "validator": validador_plano,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção plano criado com sucesso")

    validador_disciplina = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cod_disc", "nome"],
            "properties": {
                "cod_disc": {
                    "bsonType": "string",
                    "maxLength": 8
                },
                "nome": {
                    "bsonType": "string",
                    "maxLength": 40
                },
                "pre_req": {
                    "bsonType": ["string", "null"],
                    "maxLength": 8
                },
                "creditos": {
                    "bsonType": ["int", "long", "null"],
                    "minimum": 1,
                    "maximum": 11
                },
                "depto_responsavel": {
                    "bsonType": ["string", "null"],
                    "maxLength": 5
                }
            }
        }
    }

    banco.command({
        "collMod": "disciplina",
        "validator": validador_disciplina,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção disciplina criado com sucesso")

    validador_semestre = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["ano", "semestre"],
            "properties": {
                "ano": {
                    "bsonType": ["int", "long"]
                },
                "semestre": {
                    "bsonType": ["int", "long"]
                },
                "data_inicio": {
                    "bsonType": ["date", "null"]
                },
                "data_fom": {
                    "bsonType": ["date", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "semestre",
        "validator": validador_semestre,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção semestre criado com sucesso")

    validador_sala = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_sala"],
            "properties": {
                "id_sala": {
                    "bsonType": ["int", "long"]
                },
                "descricao": {
                    "bsonType": ["string", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "sala",
        "validator": validador_sala,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção sala criado com sucesso")

    validador_horario = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_horario", "dia", "slot"],
            "properties": {
                "id_horario": {
                    "bsonType": ["int", "long"]
                },
                "dia": {
                    "bsonType": "string",
                    "maxLength": 15
                },
                "slot": {
                    "bsonType": ["int", "long"]
                }
            }
        }
    }

    banco.command({
        "collMod": "horario",
        "validator": validador_horario,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção horario criado com sucesso")

    validador_turma = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "cod_disc"],
            "properties": {
                "id_turma": {
                    "bsonType": ["int", "long"]
                },
                "cod_disc": {
                    "bsonType": "string",
                    "maxLength": 8
                },
                "numero": {
                    "bsonType": ["int", "long", "null"]
                },
                "ano": {
                    "bsonType": ["int", "long", "null"]
                },
                "semestre": {
                    "bsonType": ["int", "long", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "turma",
        "validator": validador_turma,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção turma criado com sucesso")

    validador_leciona = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "mat_professor"],
            "properties": {
                "id_turma": {
                    "bsonType": ["int", "long"]
                },
                "mat_professor": {
                    "bsonType": "string",
                    "maxLength": 7
                }
            }
        }
    }

    banco.command({
        "collMod": "leciona",
        "validator": validador_leciona,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção leciona criado com sucesso")

    validador_alocacao = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "id_horario"],
            "properties": {
                "id_turma": {
                    "bsonType": ["int", "long"]
                },
                "id_horario": {
                    "bsonType": ["int", "long"]
                },
                "id_sala": {
                    "bsonType": ["int", "long", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "alocacao",
        "validator": validador_alocacao,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção alocacao criado com sucesso")

    validador_cursa = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante", "id_turma"],
            "properties": {
                "mat_estudante": {
                    "bsonType": "string",
                    "maxLength": 7
                },
                "id_turma": {
                    "bsonType": ["int", "long"]
                },
                "nota": {
                    "bsonType": ["double", "int", "long", "null"]
                }
            }
        }
    }

    banco.command({
        "collMod": "cursa",
        "validator": validador_cursa,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Validador da coleção cursa criado com sucesso")

#CRUD usuário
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

#CRUD estudante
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

#Gerar IDs de vínculo e curso
def gerar_id(nome_contador):
    contador = banco["contadores"].find_one_and_update({"_id": nome_contador}, {"$inc": {"sequencia": 1}}, upsert=True, return_document=ReturnDocument.AFTER)
    return contador["sequencia"]

#CRUD vínculo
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

#CRUD curso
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
from Banco.conexao import banco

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
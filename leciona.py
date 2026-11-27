from db import executar

SELECT_LECIONA = """
    SELECT l.id_turma, t.cod_disc, d.nome, t.ano, t.semestre, l.mat_professor, u.nome
    FROM universidade.leciona l
    JOIN universidade.turma t ON t.id_turma = l.id_turma
    JOIN universidade.disciplina d ON d.cod_disc = t.cod_disc
    JOIN universidade.professor p ON p.mat_professor = l.mat_professor
    LEFT JOIN universidade.usuario u ON u.cpf = p.cpf
"""


def buscar_leciona(id_turma):
    return executar(SELECT_LECIONA + " WHERE l.id_turma = %s", (id_turma,), buscar=True)


def listar_leciona():
    linhas = executar(SELECT_LECIONA + " ORDER BY l.id_turma", buscar=True)
    print("(turma, código, disciplina, ano, semestre, matrícula, professor)")
    for l in linhas or []:
        print(l)


def inserir_leciona(id_turma, mat):
    n = executar("INSERT INTO universidade.leciona (id_turma, mat_professor) VALUES (%s, %s)",
                 (id_turma, mat))
    if n:
        print("Inserido:", buscar_leciona(id_turma))
    else:
        print("Dica: a turma e o professor precisam existir, e o par não pode repetir.")


def atualizar_leciona(id_turma, mat_antigo, mat_novo):
    """A chave é (turma, professor): atualizar = trocar o professor da turma."""
    print("Antes: ", buscar_leciona(id_turma))
    n = executar("""UPDATE universidade.leciona SET mat_professor = %s
                    WHERE id_turma = %s AND mat_professor = %s""",
                 (mat_novo, id_turma, mat_antigo))
    if n == 0:
        print("Esse professor não leciona essa turma.")
    elif n:
        print("Depois:", buscar_leciona(id_turma))


def excluir_leciona(id_turma, mat):
    print("Antes: ", buscar_leciona(id_turma))
    n = executar("DELETE FROM universidade.leciona WHERE id_turma = %s AND mat_professor = %s",
                 (id_turma, mat))
    if n == 0:
        print("Esse professor não leciona essa turma.")
    elif n:
        print("Depois:", buscar_leciona(id_turma))

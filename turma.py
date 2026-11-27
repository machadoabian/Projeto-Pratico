from psycopg2 import sql
from db import executar

CAMPOS = ["cod_disc", "numero", "ano", "semestre"]

SELECT_TURMA = """
    SELECT t.id_turma, t.cod_disc, d.nome, t.numero, t.ano, t.semestre
    FROM universidade.turma t
    JOIN universidade.disciplina d ON d.cod_disc = t.cod_disc
"""


def buscar_turma(id_turma):
    return executar(SELECT_TURMA + " WHERE t.id_turma = %s", (id_turma,), buscar=True)


def listar_turmas():
    linhas = executar(SELECT_TURMA + " ORDER BY t.id_turma", buscar=True)
    print("(id, código, disciplina, número, ano, semestre)")
    for l in linhas or []:
        print(l)


def listar_disciplinas():
    linhas = executar("SELECT cod_disc, nome FROM universidade.disciplina ORDER BY cod_disc", buscar=True)
    for l in linhas or []:
        print(l)


def semestre_existe(ano, semestre):
    r = executar("SELECT 1 FROM universidade.semestre WHERE ano = %s AND semestre = %s",
                 (ano, semestre), buscar=True)
    return bool(r)


def cadastrar_semestre(ano, semestre):
    n = executar("INSERT INTO universidade.semestre (ano, semestre) VALUES (%s, %s)", (ano, semestre))
    if n:
        print(f"Semestre {ano}/{semestre} cadastrado.")


def inserir_turma(cod_disc, numero, ano, semestre):
    # id_turma não é informado: vem da sequência seq_turma
    r = executar("""INSERT INTO universidade.turma (cod_disc, numero, ano, semestre)
                    VALUES (%s,%s,%s,%s) RETURNING id_turma""",
                 (cod_disc, numero, ano, semestre), buscar=True)
    if r:
        print("Inserida:", buscar_turma(r[0][0]))
    else:
        print("Dica: a disciplina e o semestre precisam existir, e a combinação "
              "(disciplina, número, ano, semestre) não pode repetir.")


def atualizar_turma(id_turma, campo, valor):
    if campo not in CAMPOS:
        print("Campo inválido. Opções:", CAMPOS)
        return
    print("Antes: ", buscar_turma(id_turma))
    comando = sql.SQL("UPDATE universidade.turma SET {} = %s WHERE id_turma = %s") \
        .format(sql.Identifier(campo))
    n = executar(comando, (valor, id_turma))
    if n == 0:
        print("Nenhuma turma com esse id.")
    elif n:
        print("Depois:", buscar_turma(id_turma))


def excluir_turma(id_turma):
    profs = executar("SELECT mat_professor FROM universidade.leciona WHERE id_turma = %s",
                     (id_turma,), buscar=True) or []
    alunos = executar("SELECT count(*) FROM universidade.cursa WHERE id_turma = %s",
                      (id_turma,), buscar=True)
    print("Professores em leciona (somem - CASCADE):", [p[0] for p in profs])
    print("Alunos em cursa (somem - CASCADE):", alunos[0][0] if alunos else 0)

    n = executar("DELETE FROM universidade.turma WHERE id_turma = %s", (id_turma,))
    if n == 0:
        print("Nenhuma turma com esse id.")
    elif n:
        print("Turma excluída.")
        print("Leciona depois:",
              executar("SELECT * FROM universidade.leciona WHERE id_turma = %s", (id_turma,), buscar=True))
        print("Cursa depois:",
              executar("SELECT count(*) FROM universidade.cursa WHERE id_turma = %s", (id_turma,), buscar=True))

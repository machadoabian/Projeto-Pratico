from psycopg2 import sql
from db import executar

FORMACOES = ["Graduação", "Especialização", "Mestrado", "Doutorado"]
JORNADAS = ["20h", "40h", "DE"]
CAMPOS = ["departamento", "formacao", "data_admissao", "tipo_jornada_trabalho", "salario"]

SELECT_PROFESSOR = """
    SELECT p.mat_professor, p.cpf::text, u.nome, p.departamento, p.formacao,
           p.data_admissao, p.tipo_jornada_trabalho, p.salario
    FROM universidade.professor p
    LEFT JOIN universidade.usuario u ON u.cpf = p.cpf
"""


def buscar_professor(mat):
    return executar(SELECT_PROFESSOR + " WHERE p.mat_professor = %s", (mat,), buscar=True)


def listar_professores():
    linhas = executar(SELECT_PROFESSOR + " ORDER BY p.mat_professor", buscar=True)
    print("(matrícula, cpf, nome, depto, formação, admissão, jornada, salário)")
    for l in linhas or []:
        print(l)


def listar_departamentos():
    linhas = executar("SELECT cod_depto, nome FROM universidade.departamento ORDER BY cod_depto", buscar=True)
    print("Departamentos válidos:", [l[0] for l in linhas or []])


def valor_valido(campo, valor):
    """Confere os campos ENUM antes de mandar para o banco."""
    if campo == "formacao" and valor is not None and valor not in FORMACOES:
        print("Formação inválida. Opções:", FORMACOES)
        return False
    if campo == "tipo_jornada_trabalho" and valor is not None and valor not in JORNADAS:
        print("Jornada inválida. Opções:", JORNADAS)
        return False
    return True


def inserir_professor(mat, cpf, depto, formacao, admissao, jornada, salario):
    if not (valor_valido("formacao", formacao) and valor_valido("tipo_jornada_trabalho", jornada)):
        return
    n = executar("""INSERT INTO universidade.professor
                    (mat_professor, cpf, departamento, formacao, data_admissao,
                     tipo_jornada_trabalho, salario)
                    VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                 (mat, cpf, depto, formacao, admissao, jornada, salario))
    if n:
        print("Inserido:", buscar_professor(mat))
    else:
        print("Dica: o CPF precisa existir em usuario e o departamento em departamento.")


def atualizar_professor(mat, campo, valor):
    if campo not in CAMPOS:
        print("Campo inválido. Opções:", CAMPOS)
        return
    if not valor_valido(campo, valor):
        return
    print("Antes: ", buscar_professor(mat))
    comando = sql.SQL("UPDATE universidade.professor SET {} = %s WHERE mat_professor = %s") \
        .format(sql.Identifier(campo))
    n = executar(comando, (valor, mat))
    if n == 0:
        print("Nenhum professor com essa matrícula.")
    elif n:
        print("Depois:", buscar_professor(mat))


def excluir_professor(mat):
    # mostra o que vai ser afetado ANTES de apagar
    turmas = executar("SELECT id_turma FROM universidade.leciona WHERE mat_professor = %s",
                      (mat,), buscar=True) or []
    chefia = executar("SELECT cod_depto FROM universidade.departamento WHERE chefe = %s",
                      (mat,), buscar=True) or []
    print("Turmas que ele leciona (somem de leciona - CASCADE):", [t[0] for t in turmas])
    print("Departamentos que ele chefia (chefe vira NULL):", [c[0] for c in chefia])

    n = executar("DELETE FROM universidade.professor WHERE mat_professor = %s", (mat,))
    if n == 0:
        print("Nenhum professor com essa matrícula.")
    elif n:
        print("Professor excluído.")
        print("Leciona depois:",
              executar("SELECT * FROM universidade.leciona WHERE mat_professor = %s", (mat,), buscar=True))
        for c in chefia:
            print("Departamento depois:",
                  executar("SELECT cod_depto, nome, chefe FROM universidade.departamento WHERE cod_depto = %s",
                           (c[0],), buscar=True))

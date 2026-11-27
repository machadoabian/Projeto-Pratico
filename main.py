import usuario
import professor
import turma
import leciona


# ---------- funções de entrada ----------
def texto(msg):
    """Texto vazio vira None (NULL no banco)."""
    return input(msg).strip() or None


def numero(msg, tipo=int):
    """Converte para int/float; vazio ou inválido vira None."""
    valor = input(msg).strip()
    if not valor:
        return None
    try:
        return tipo(valor.replace(",", "."))
    except ValueError:
        print("Valor numérico inválido, será gravado como vazio.")
        return None


def lista(msg):
    """'a@x.com, b@y.com' -> ['a@x.com', 'b@y.com']"""
    valor = input(msg).strip()
    return [x.strip() for x in valor.split(",")] if valor else None


def opcoes_crud(nome):
    print(f"\n--- {nome} ---\n1 Inserir  2 Listar  3 Atualizar  4 Excluir  0 Voltar")
    return input("Opção: ").strip()


# ---------- menus de cada tabela ----------
def menu_usuario():
    while True:
        op = opcoes_crud("USUÁRIO")
        if op == "1":
            usuario.inserir_usuario(input("CPF: "), input("Nome: "),
                                    texto("Nascimento (AAAA-MM-DD): "),
                                    lista("Emails (separados por vírgula): "),
                                    lista("Telefones (separados por vírgula): "),
                                    texto("Login: "), texto("Senha: "))
        elif op == "2":
            usuario.listar_usuarios()
        elif op == "3":
            campo = input(f"Campo {usuario.CAMPOS}: ").strip()
            if campo in ("email", "telefone"):
                valor = lista("Novo valor (separados por vírgula): ")
            else:
                valor = texto("Novo valor: ")
            usuario.atualizar_usuario(input("CPF: "), campo, valor)
        elif op == "4":
            usuario.excluir_usuario(input("CPF: "))
        elif op == "0":
            return


def menu_professor():
    while True:
        op = opcoes_crud("PROFESSOR")
        if op == "1":
            professor.listar_departamentos()
            professor.inserir_professor(
                input("Matrícula (ex.: P1600): ").strip(),
                texto("CPF (precisa existir em usuario): "),
                texto("Departamento: "),
                texto(f"Formação {professor.FORMACOES}: "),
                texto("Data de admissão (AAAA-MM-DD): "),
                texto(f"Jornada {professor.JORNADAS}: "),
                numero("Salário: ", float))
        elif op == "2":
            professor.listar_professores()
        elif op == "3":
            campo = input(f"Campo {professor.CAMPOS}: ").strip()
            valor = numero("Novo valor: ", float) if campo == "salario" else texto("Novo valor: ")
            professor.atualizar_professor(input("Matrícula: ").strip(), campo, valor)
        elif op == "4":
            professor.excluir_professor(input("Matrícula: ").strip())
        elif op == "0":
            return


def menu_turma():
    while True:
        op = opcoes_crud("TURMA")
        if op == "1":
            turma.listar_disciplinas()
            cod = input("Código da disciplina: ").strip()
            num = numero("Número da turma: ")
            ano = numero("Ano: ")
            sem = numero("Semestre (1 ou 2): ")
            if not turma.semestre_existe(ano, sem):
                if input(f"Semestre {ano}/{sem} não existe. Cadastrar? (s/n): ").lower() == "s":
                    turma.cadastrar_semestre(ano, sem)
            turma.inserir_turma(cod, num, ano, sem)
        elif op == "2":
            turma.listar_turmas()
        elif op == "3":
            campo = input(f"Campo {turma.CAMPOS}: ").strip()
            valor = texto("Novo valor: ") if campo == "cod_disc" else numero("Novo valor: ")
            turma.atualizar_turma(numero("Id da turma: "), campo, valor)
        elif op == "4":
            turma.excluir_turma(numero("Id da turma: "))
        elif op == "0":
            return


def menu_leciona():
    while True:
        op = opcoes_crud("LECIONA")
        if op == "1":
            leciona.inserir_leciona(numero("Id da turma: "), input("Matrícula do professor: ").strip())
        elif op == "2":
            leciona.listar_leciona()
        elif op == "3":
            leciona.atualizar_leciona(numero("Id da turma: "),
                                      input("Matrícula do professor atual: ").strip(),
                                      input("Matrícula do novo professor: ").strip())
        elif op == "4":
            leciona.excluir_leciona(numero("Id da turma: "), input("Matrícula do professor: ").strip())
        elif op == "0":
            return


# ---------- menu principal ----------
while True:
    print("\n===== CRUD UNIVERSIDADE =====")
    print("1 Usuário  2 Professor  3 Turma  4 Leciona  0 Sair")
    escolha = input("Tabela: ").strip()
    if escolha == "1":
        menu_usuario()
    elif escolha == "2":
        menu_professor()
    elif escolha == "3":
        menu_turma()
    elif escolha == "4":
        menu_leciona()
    elif escolha == "0":
        break

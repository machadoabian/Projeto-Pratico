from Banco.conexao import testar_conexao
from Banco.colecoes import criar_colecoes, remover_colecao_incorreta
from Banco.indices import criar_indices
from Banco.validadores import criar_validadores
from CRUD.usuarioMongoDB import (criar_usuario, listar_usuarios, atualizar_usuario, deletar_usuario)
from CRUD.estudanteMongoDB import (criar_estudante, listar_estudantes, atualizar_estudante, deletar_estudante)
from CRUD.cursoMongoDB import (criar_curso, listar_cursos, atualizar_curso, deletar_curso)
from CRUD.vinculoMongoDB import (criar_vinculo, listar_vinculos, atualizar_vinculo, deletar_vinculo)

def menu():
    print("=== SISTEMA DA UNIVERSIDADE ===")
    print("1. CRUD de usuário")
    print("2. CRUD de estudante")
    print("3. CRUD de curso")
    print("4. CRUD de vínculo")
    print("0. Sair")

def menu_usuario():
    print("=== CRUD de usuário ===")
    print("1. Criar usuário")
    print("2. Listar usuários")
    print("3. Atualizar usuário")
    print("4. Excluir usuário")
    print("0. Voltar")

def crud_usuario():
    opcao = ""

    while opcao != "0":
        menu_usuario()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("=== CADASTRAR USUÁRIO ===")

            cpf = input("CPF: ")
            nome = input("Nome: ")
            login = input("Login: ")
            senha = input("Senha: ")

            criar_usuario(cpf, nome, login=login, senha=senha)
        elif opcao == "2":
            print("=== USUÁRIOS CADASTRADOS ===")
            listar_usuarios()
        elif opcao == "3":
            print("=== ATUALIZAR USUÁRIO ===")

            cpf = input("CPF: ")
            nome = input("Novo nome: ")

            atualizar_usuario(cpf, {"nome": nome})
        elif opcao == "4":
            print ("=== DELETAR USUÁRIO ===")
            cpf = input("CPF: ")

            deletar_usuario(cpf)
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida. Tente novamente.")

def menu_estudante():
    print("=== CRUD de estudante ===")
    print("1. Criar estudante")
    print("2. Listar estudantes")
    print("3. Atualizar estudante")
    print("4. Excluir estudante")
    print("0. Voltar")

def crud_estudante():
    opcao = ""

    while opcao != "0":
        menu_estudante()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("=== CADASTRAR ESTUDANTE ===")

            matricula = input("Matrícula: ")
            cpf = input("CPF: ")
            mc = input("Média acumulada: ")
            ano_ingresso = input("Ano de ingresso: ")

            criar_estudante(matricula, cpf if cpf else None, float(mc) if mc else None, int(ano_ingresso) if ano_ingresso else None)
        elif opcao == "2":
            print("=== ESTUDANTES CADASTRADOS ===")
            listar_estudantes()
        elif opcao == "3":
            print("=== ATUALIZAR ESTUDANTE ===")

            matricula = input("Matrícula: ")
            mc = input("Nova média acumulada: ")

            atualizar_estudante(matricula, {"MC": float(mc)})
        elif opcao == "4":
            print ("=== DELETAR ESTUDANTE ===")
            matricula = input("Matrícula: ")

            deletar_estudante(matricula)
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida. Tente novamente.")

def menu_curso():
    print("=== CRUD de curso ===")
    print("1. Criar curso")
    print("2. Listar cursos")
    print("3. Atualizar curso")
    print("4. Excluir curso")
    print("0. Voltar")

def crud_curso():
    opcao = ""
    
    while opcao != "0":
        menu_curso()
        opcao = input("Escolha uma opção: ")
    
        if opcao == "1":
            print("=== CADASTRAR CURSO ===")
    
            nome = input("Nome: ")
            turno = input("Turno: ")
            grau = input("Grau: ")
            campus = input("Campus: ")
            nivel = input("Nível: ")
    
            criar_curso(nome, turno, grau if grau else None, campus if campus else None, nivel if nivel else None)
        elif opcao == "2":
            print("=== CURSOS CADASTRADOS ===")
            listar_cursos()
        elif opcao == "3":
            print("=== ATUALIZAR CURSO ===")
    
            id_curso = int(input("ID do curso: "))
            nome = input("Novo nome: ")
    
            atualizar_curso(id_curso, {"nome": nome})
        elif opcao == "4":
            print ("=== DELETAR CURSO ===")
            id_curso = int(input("ID do curso: "))
    
            deletar_curso(id_curso)
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida. Tente novamente.")

def menu_vinculo():
    print("=== CRUD de vínculo ===")
    print("1. Criar vínculo")
    print("2. Listar vínculo")
    print("3. Atualizar vínculo")
    print("4. Excluir vínculo")
    print("0. Voltar")

def crud_vinculo():
    opcao = ""
    
    while opcao != "0":
        menu_vinculo()
        opcao = input("Escolha uma opção: ")
    
        if opcao == "1":
            print("=== CADASTRAR VÍNCULO ===")
    
            matricula = input("Matrícula: ")
            curso = int(input("ID do curso: "))
            status = input("Status: ")
    
            criar_vinculo(matricula, curso, status=status if status else None)
        elif opcao == "2":
            print("=== VÍNCULOS CADASTRADOS ===")
            listar_vinculos()
        elif opcao == "3":
            print("=== ATUALIZAR VÍNCULO ===")
    
            id_vinculo = int(input("ID do vínculo: "))
            status = input("Novo status: ")
    
            atualizar_vinculo(id_vinculo, {"status": status})
        elif opcao == "4":
            print ("=== DELETAR VÍNCULO ===")
            id_vinculo = input("ID do vínculo: ")
    
            deletar_vinculo(id_vinculo)
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida. Tente novamente.")

def main():
    print("=== SISTEMA DA UNIVERSIDADE ===")

    if not testar_conexao():
        print("Falha na conexão com o banco de dados. Verifique as configurações.")
        return

    criar_colecoes()
    criar_indices()
    criar_validadores()

    opcao = ""

    while opcao != "0":
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            crud_usuario()
        elif opcao == "2":
            crud_estudante()
        elif opcao == "3":
            crud_curso()
        elif opcao == "4":
            crud_vinculo()
        elif opcao == "0":
            print("Saindo do sistema...")
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
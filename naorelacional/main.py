from db import (testar_conexao, criar_colecoes, criar_indices, criar_validadores,
                criar_usuario, listar_usuarios, atualizar_usuario, deletar_usuario,
                criar_estudante, listar_estudantes, atualizar_estudante, deletar_estudante)

def menu():
    print("=== SISTEMA DA UNIVERSIDADE ===")
    print("1. Criar usuário")
    print("2. Listar usuários")
    print("3. Atualizar usuário")
    print("4. Deletar usuário")
    print("0. Sair")

def main():
    print("=== SISTEMA DA UNIVERSIDADE ===")

    if not testar_conexao():
        print("Falha na conexão com o banco de dados. Verifique as configurações.")
        return

    criar_colecoes()
    criar_indices()
    criar_validadores()
    criar_estudante(
    mat_estudante="2026001",
    cpf="12121212121",
    MC=8.5,
    ano_ingresso=2026
    )
    print("\n=== ESTUDANTES CADASTRADOS ===")
    listar_estudantes()
    atualizar_estudante(
    "2026001",
    {"MC": 9.0}
    )
    listar_estudantes()
    print("\n=== EXCLUINDO ESTUDANTE ===")
    deletar_estudante("2026001")
    print("\n=== ESTUDANTES APÓS EXCLUSÃO ===")
    listar_estudantes()

    opcao = ""

    while opcao != "0":
        menu()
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

            cpf = input("CPF do usuário: ")
            nome = input("Novo nome: ")

            atualizar_usuario(cpf, {"nome": nome})
        elif opcao == "4":
            print("=== DELETAR USUÁRIO ===")

            cpf = input("CPF do usuário: ")
            deletar_usuario(cpf)
        elif opcao == "0":
            print("Saindo do sistema...")
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
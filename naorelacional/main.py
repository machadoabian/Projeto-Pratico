from db import testar_conexao, criar_colecoes, criar_indices, criar_validadores

def main():
    print("=== SISTEMA DA UNIVERSIDADE - NoSQL ===")
    if testar_conexao():
        criar_colecoes()
        criar_indices()
        criar_validadores()

if __name__ == "__main__":
    main()
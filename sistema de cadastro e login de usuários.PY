
usuarios = {}

def cadastrar():
    print("\n=== CADASTRO ===")

    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")

    if nome in usuarios:
        print("Esse usuário já existe!")
    else:
        usuarios[nome] = senha
        print("Cadastro realizado com sucesso!")


def login():
    print("\n=== LOGIN ===")

    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")

    if nome in usuarios and usuarios[nome] == senha:
        print("Login realizado com sucesso!")
        print("Bem-vindo,", nome)
    else:
        print("Usuário ou senha incorretos!")


while True:

    print("\n====== SISTEMA DE USUÁRIOS ======")
    print("1 - Cadastrar usuário")
    print("2 - Fazer login")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        login()

    elif opcao == "3":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")
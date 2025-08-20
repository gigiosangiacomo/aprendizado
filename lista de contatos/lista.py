print("LISTA DE CONTATOS")

contatos = []

def adicionar_contato():
    nome = input("Nome: ")
    telefone = input("Telefone: ")

    contato = {
        "nome": nome,
        "telefone": telefone
    }

    contatos.append(contato)
    print("Você adicionou um novo contato!")

def listar_contatos():
    for contato in contatos:
        print(f"{contato["nome"]} - {contato["telefone"]}")

def remover_contato():
    nome_remover = input("Digite o nome do contato que deseja remover: ")
    for contato in contatos:
        if contato["nome"] == nome_remover:
            contatos.remove(contato)
            print(f"Contato {nome_remover} foi removido de sua lista!")
            break
        else:
            print("Contato não encontrado!")
    
while True:
    print("""
          1 = Adicionar contato
          2 = Mostrar lista de contatos
          3 = Remover contato
          4 = Sair
          """)
    
    opcao = int(input("Selecione uma das opções apresentadas: 2"))
    if opcao == 1:
        adicionar_contato()

    elif opcao == 2:
        listar_contatos()

    elif opcao == 3:
        remover_contato()

    elif opcao == 4:
        break

    else:
        print("Opção inválida, tente novamente!")

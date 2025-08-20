import time

print("-SISTEMA DE GERENCIAMENTO DE ESTOQUE-")

fornecedores = []

# Função para adicionar fornecedores
def adicionar_fornecedores():
    nome = input("Digite o nome do fornecedor: ")
    cnpj = input("CNPJ: ")  # agora como string

    fornecedor = {
        "nome": nome,
        "cnpj": cnpj,
        "produtos": []
    }
    fornecedores.append(fornecedor)
    print(f"Fornecedor '{nome}' adicionado com sucesso!\n")


# Função para adicionar produtos a um fornecedor
def adicionar_produto():
    cnpj = input("Digite o CNPJ do fornecedor para adicionar o produto: ")
    for fornecedor in fornecedores:
        if fornecedor["cnpj"] == cnpj:
            nome_produto = input("Nome do produto: ")
            preco = float(input("Preço do produto: "))
            quantidade = int(input("Digite a quantidade do produto a ser adicionado: "))

            produto = {
                "nome": nome_produto,
                "preco": preco,
                "quantidade": quantidade
            }
            fornecedor["produtos"].append(produto)
            print(f"Produto '{nome_produto}' adicionado ao fornecedor {fornecedor['nome']}!\n")
            return
    print("Fornecedor não encontrado!\n")
        

# Função para listar fornecedores e produtos
def listar_fornecedores():
    if not fornecedores:
        print("Nenhum fornecedor cadastrado!\n")
        return
    
    for fornecedor in fornecedores:
        print(f"Nome: {fornecedor['nome']}")
        print(f"CNPJ: {fornecedor['cnpj']}")
        
        if fornecedor["produtos"]:
            print("Produtos:")
            for produto in fornecedor["produtos"]:
                print(f"  - {produto['nome']} | Preço: R${produto['preco']:.2f} | Quantidade: {produto['quantidade']}")
        else:
            print("Nenhum produto cadastrado para este fornecedor!")
        
        print("-" * 40)


# Menu principal
while True:
    print("\n--- MENU INICIAL ---")
    print("""
1 = ADICIONAR FORNECEDOR
2 = ADICIONAR PRODUTO
3 = LISTA DE FORNECEDORES
4 = SAIR
""")
    
    opcao = input("Digite a opção desejada: ")

    if opcao == "1":
        adicionar_fornecedores()
    elif opcao == "2":
        adicionar_produto()
    elif opcao == "3":
        listar_fornecedores()
    elif opcao == "4":
        print("Saindo...")
        time.sleep(2)
        break
    else:
        print("Opção inválida!")
